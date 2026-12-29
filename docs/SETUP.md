# Setup guide

Do the parts in order. Never paste a password, client secret, sign-in address or token into a chat, an issue or a file.

## 1. YouTube channel (you, about 10 minutes)
1. Sign in to youtube.com with the Google account that should own the channel. Select your profile picture, then **Create a channel**.
2. Enter the name, choose a handle and add a picture. The name and About text are in `docs/CHANNEL.md`.
3. In YouTube Studio, open **Settings > Channel > Feature eligibility** and verify your phone number. Custom thumbnails need this.
4. In **Settings > Channel > Advanced settings**, set the audience to "No, set this channel as not made for kids".
5. In **Customization**, paste the About text.

## 2. GitHub
GitHub allows one free personal account per person, so a second personal account can break its terms. A free **organization** keeps the channel separate from your professional profile instead.
1. In GitHub, select **+ > New organization > Free**. Name it after the channel. In **People**, keep your membership **Private**.
2. Create an empty **public** repository there, such as `low-level-design-lessons`. Public repositories get free Actions minutes. Draft scripts will be visible; videos won't be.
3. Commits can still show your GitHub username. To hide it, use a machine account that does nothing except run this automation, and connect Claude to that account.
4. Give the Claude GitHub app access to this repository only: https://github.com/apps/claude
5. Put this project's files on `main`. Set `repo_url` in `channel.json` to the repository address and commit it.
6. In **Settings > Rules > Rulesets**, protect `main`: require a pull request, and block force pushes and deletion.

## 3. Google Cloud (you, about 30 minutes)
1. At https://console.cloud.google.com create a new project for this channel only. Link a billing account. In **Billing > Budgets & alerts**, add a $5 monthly alert. An alert warns you; it does not stop charges.
2. Open **Google Auth Platform**. Set the app name and your email, and choose **External** as the audience. Add your own address as a test user.
3. Open Cloud Shell (the `>_` button), then run this with your own values:

       git clone https://github.com/OWNER/REPO.git && cd REPO
       PROJECT_ID=... GITHUB_REPO=OWNER/REPO APPROVER_EMAIL=you@gmail.com bash infra/setup.sh

4. Your project probably has no Google "organization", so finish the sign-in for the review page in the console. Open **Cloud Run > lld-review > Security > Identity-Aware Proxy**, follow the prompt to configure an OAuth client, and add only your own address as an **IAP-secured Web App User**. If `setup.sh` stopped with a message about this, run it again afterwards.
5. Copy the four values it prints into the repository's **Settings > Secrets and variables > Actions > Variables**.
6. Check it: open REVIEW_URL signed in as yourself, and you should see an empty list. Open it in a private window with another account, and you should be refused.

## 4. Connect YouTube (you, in Cloud Shell)
1. In **Google Auth Platform > Clients**, create a client of type **Desktop app**.
2. Run `python3 infra/youtube_signin.py`. It hides what you paste, checks the channel name with you, and saves the sign-in to Secret Manager. Only the publishing job can read it.
3. Run `setup.sh` again with the `YOUTUBE_CHANNEL_ID` it prints.
4. While the app's status is **Testing**, Google ends this sign-in after 7 days. Under **Audience**, select **Publish app** so that it lasts. Your own app can show an "unverified app" warning. If **Publish app** is greyed out, complete the Branding page; otherwise repeat step 2 each week.

## 5. Public uploads need Google's audit
YouTube locks every API upload from an unaudited project as private. You can't appeal or switch it to public: the video must be uploaded again another way.
1. Apply with the YouTube API Services audit form: https://support.google.com/youtube/contact/yt_api_form . Describe it as a private tool that uploads your own videos to your own channel after you approve each one.
2. Until Google confirms the audit in writing, leave `API_PROJECT_AUDITED=false`. The job then refuses to upload, and the approved page gives you the exact files to upload by hand in YouTube Studio.
3. No API call reports whether a project is audited. Google's confirmation is the proof. After each upload the job also asks YouTube for the video's status, and it only says "published" if the answer is public.

**If you upload an episode by hand,** include its `lesson-NNN` tag. The job then knows that the episode is already on the channel.
The job can't count your manual uploads towards the one-a-day limit.

## 6. Dry run in the cloud
1. Leave `PUBLISH_ENABLED=false`. Push episode 001 to a branch named `claude/episode-001`.
2. When the commit shows **review-ready**, open its link, watch the video, and select **Approve and publish**.
3. The page must say "Not uploaded: publishing is switched off".

## 7. Go live
1. After the audit is confirmed, run `setup.sh` again with `PUBLISH_ENABLED=true API_PROJECT_AUDITED=true` and your channel ID. Always pass every value: anything left out returns to its safe default.
2. Create the daily task from `docs/DAILY_PROMPT.md`:
   - Schedule `CRON_TZ=America/New_York 0 9 * * *`, which follows daylight saving time. Runs can start a little late.
   - Repository: this one only. Connectors: Gmail only. Environment variables and secrets: none.
3. At https://claude.ai/settings/usage keep **usage credits** off, so a run stops at your plan's limit instead of costing extra.

## Everyday use
- Rejecting or approving is final for that version. To change something, ask Claude to edit the episode's branch. A new version arrives with its own approval.
- If two episodes are approved on one day, the second waits. Select **Try publishing again** on its page the next day.
- "Needs a manual check" means an upload stopped and its result is unknown. Look in YouTube Studio before doing anything else.
- Merge an episode's branch into `main` after it is published.

## If something needs to stop
Pause the task in Claude, or run `setup.sh` again without `PUBLISH_ENABLED=true`. To cut off YouTube access completely, remove the app at https://myaccount.google.com/connections .

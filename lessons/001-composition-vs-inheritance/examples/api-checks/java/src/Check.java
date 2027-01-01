/** Looks at a request and answers with an HTTP status. 200 means "fine, carry on". */
// region: check
interface Check {
    int status(Request request);
}
// endregion

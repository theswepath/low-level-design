/** One call to the API. An empty user means nobody is logged in. */
record Request(String user, int callsThisMinute) {}

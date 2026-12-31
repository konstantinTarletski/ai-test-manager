<!-- file version 2.2.0-dev.1 -->
# Terms

Shared by the project rules: key parts (skill `/tests-key-parts`), the flows and the test rules of all kinds.

- **Key part** - a part without which the main paths of the system cannot be walked and people cannot work normally
  (login is broken, the main objects are not saved), or a part where an error:
  - costs money or has legal consequences (calculations, amounts, reports to the state);
  - corrupts data that is hard to fix later;
  - goes outside (exchange with other systems);
  - lets in someone without rights;
  - happens without a person, and nobody notices it at once (scheduled jobs).

  By importance - critical or major. The list - skill `/tests-key-parts`.
- **Importance of a part:**
  - critical - without it a main path cannot be walked; money, legal consequences, data corruption, rights;
  - major - work is possible, but much harder or only with a workaround;
  - minor - inconvenient, but does not stop the work.
- **Main path** - what the system is used for every day; the list comes from the spec or from the analyst.
- **Business logic** - services: code where data is processed. Not counted: controllers, mappers, configuration,
  generated code. SQL is not part of coverage, even with complex logic: the coverage tool (JaCoCo) does not see it;
  such SQL is checked by an SQL test (`RULES[backend] -> 7. Other tests: SQL, scheduled jobs and the like -> 7.1`).
- **Complex helper** - a helper with branches or a calculation that is called from several places.
- **Time with AI** - the pure work of AI: it writes code and tests, builds, runs the tests and the runs of errors.
  Talks with the human, waiting for their answer and breaks are not counted. All hours are in these hours unless
  said otherwise: the estimates and the fact ("actually spent"); the fact - by the timestamps of the commits and the
  messages of the session, not by eye.

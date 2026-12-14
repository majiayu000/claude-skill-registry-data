---
name: testing
description: "Use for every change with code: which tests it needs, how unit and integration tests are written here, and the 95% coverage gate."
metadata:
  scope: shared
---

# Testing

## The rule

Tests prove behaviour, positive and negative. Coverage is the floor the pipeline checks, not the goal: a change is tested when every behaviour it adds or changes has a test that would fail if that behaviour broke.

xUnit for tests, Shouldly for assertions, NSubstitute for fakes. Test folders mirror the source folders. Every test has `// Arrange`, `// Act` and `// Assert` sections, tests one behaviour, and is named `Method_Should<Outcome>_<Condition>` so a failure reads as a sentence.

| Project | Tests | Database |
| --- | --- | --- |
| `tests/Application.Tests.Unit` | Handlers (repositories faked) and validators (`FluentValidation.TestHelper`) | None |
| `tests/Presentation.Tests.Unit` | Presentation classes we wrote, called directly, with `ISender` faked | None |
| `tests/Infrastructure.Tests.Integration` | The repository, through `MovieReviewsTestDatabase` | `Data Source=:memory:`, one per test, with the hand-written test data (`sample-data`) and a `FakeTimeProvider` |
| `tests/Presentation.Tests.Integration` | Real requests through the application host (`presentation-integration-tests`) | `Data Source=Tests-{Guid};Mode=Memory;Cache=Shared`, one per test class instance |

What each kind of code needs:

| Code | Positive cases | Negative cases |
| --- | --- | --- |
| Validator | A valid request has no errors; each allowed boundary value passes | One failing case per rule, asserting the message; each value just outside a boundary fails |
| Handler | The happy path returns the expected result and passes the request's values and the token to the repository | Each documented failure (not found, conflict) throws the right exception, and later calls don't happen |
| Repository | The right rows come back or change, in the right order, with paging and search applied | Unknown ids return null or false; nothing else changes |
| Endpoint, tool, resolver or function | One test per documented success status | One test per documented failure status with the problem body checked |
| Behaviour or middleware | It calls the next step and passes the result through | It stops the request when it should, and the next step isn't called |

Test the code we wrote, not the libraries under it. Leave a framework's model binding or a serializer's defaults to the framework.

## Steps

1. List the behaviours first: what the code promises, and every way it can say no. The XML docs and documented response codes are a good checklist.
2. Create `<Class>Tests.cs` in the folder that mirrors the class under test.
3. For each range or limit, test both sides with a `[Theory]`: the last value allowed and the first refused (stars `1` and `5` pass, `0` and `6` fail).
4. Handlers: fake each repository with `Substitute.For<I...Repository>()`. Assert the result, then the calls: `Received(1)` with the exact arguments and token, and `DidNotReceiveWithAnyArgs()` for work that mustn't happen after a failure.
5. Use a real `CancellationTokenSource` so you can prove the token was passed on (`cancellation`).
6. To check a log message, pass a `FakeLogger<T>` and assert on `logger.Collector`.
7. Repository tests: a `sealed`, `IDisposable` class with `private readonly MovieReviewsTestDatabase database = new();`. Find rows by their known values, not by position, and assert times against `this.database.TimeProvider`.
8. Override settings in memory through the test host's constructor, never by editing appsettings files or leaving environment variables set.
9. Fixing a bug? Write the test that shows it first, watch it fail, then fix the code.
10. Run the coverage command last, to find behaviour you forgot, not to pick lines to cover.

## Example

Pattern first, then the sample that shows it. The paths below are in the sample movies, authors and reviews. Once you've replaced those with your own, copy the nearest file of yours that does the same job.

| What | Where |
| --- | --- |
| A handler: happy path, not found, the token and calls that mustn't happen | `tests/Application.Tests.Unit/Reviews/Commands/UpdateReview/UpdateReviewHandlerTests.cs` |
| A validator: one valid case and a `[Theory]` per rule with both sides of each boundary | `tests/Application.Tests.Unit/Reviews/Commands/CreateReview/CreateReviewValidatorTests.cs` |
| A log message checked with `FakeLogger<T>` | `tests/Application.Tests.Unit/Common/Behaviours/LoggingBehaviourTests.cs` |
| Repository tests against a private database | `tests/Infrastructure.Tests.Integration/Databases/MovieReviews/EntityFrameworkMovieReviewsRepositoryTests.cs` |
| The test database fixture | `tests/Infrastructure.Tests.Integration/Databases/MovieReviews/MovieReviewsTestDatabase.cs` |

## Coverage

Total line coverage across every test project, merged into one report, must be at least 95%. The pipeline fails below that, and nobody lowers the number. Measure it locally the same way, from the repository root:

``` bash
dotnet test -m:1 \
  -p:CollectCoverage=true -p:CoverletOutput=../results/ -p:MergeWith="../results/coverage.json" \
  -p:CoverletOutputFormat=opencover%2cjson \
  -p:ExcludeByFile="**/Program.cs%2c**/Migrations/*.cs%2c**/obj/**/*.cs" \
  -p:ExcludeByAttribute="GeneratedCodeAttribute"
```

The last table printed shows the merged total. Only these are excluded: `Program.cs`, `Migrations/*.cs`, generated code (`obj/**`, `[GeneratedCode]`), and wiring and plain models marked `[ExcludeFromCodeCoverage]` (`DependencyInjection`, startup extensions, database models with no logic). Uncovered lines usually mean a missing behaviour test, or a branch that can't happen and code that can be simpler.

## Don't

- Stop at the happy path, or test only values in the middle of a range.
- Put two behaviours in one test, or write a test with no assertion or one that can't fail.
- Use `Assert.Equal`, FluentAssertions or Moq. Shouldly and NSubstitute only.
- Test private methods, or go through the database in a unit test.
- Use the EF Core InMemory provider, share a database across tests with `IClassFixture` or `ICollectionFixture`, write to `movie-reviews.db`, or depend on test order.
- Use random data where the value matters to the assertion. Pick it, or find a known row (`sample-data`).
- Lower the threshold, widen the exclusions, or put `[ExcludeFromCodeCoverage]` on a handler, validator, repository, endpoint or mapper.

## Check

``` bash
dotnet test
```

Then run the coverage command above, and read the test names for the class you changed: each behaviour, success and failure, should have its own line.

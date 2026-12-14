---
name: logging-and-telemetry
description: "Use when adding a log line, span, metric or tag, changing log levels or where telemetry goes, or reading logs and traces locally."
metadata:
  scope: shared
---

# Logging and telemetry

## The rule

Serilog writes the logs; OpenTelemetry carries traces, metrics and logs out over OTLP and nothing else. No vendor SDK, no Aspire package, nothing that ties the code to one backend. Application and Infrastructure log through `ILogger<T>` and trace with `System.Diagnostics`, so they never reference Serilog or an OpenTelemetry package. Only the presentation layer's startup knows about either.

Traces and metrics are always collected; they're exported, with the logs, only when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. The app sends to an OpenTelemetry Collector (`otel-collector.yaml`), never straight to a backend, and the collector decides where things go.

Every use case is already covered: `LoggingBehaviour` (`src/Application/Common/Behaviours/LoggingBehaviour.cs`) logs it at `Information` with its time, and starts a span named after the request with an `application.request.outcome` tag. Requests and EF Core queries are recorded by their own instrumentation. An unexpected exception is logged once, by the class that turns it into a response.

Sinks per environment, levels, the properties on every event, what the presentation layer instruments and the watch list of signals that aren't stable yet are in `references/settings.md`. Read it when you change configuration, not for a new log line or span.

## Steps

1. A new use case needs nothing. Check what the instrumentation already records before writing any telemetry code.
2. To log, take `ILogger<T>` through the constructor and write each message as a `[LoggerMessage]` method on a `partial` class, with named PascalCase holes, in a `#region Log Messages` at the bottom of the class.
3. Pick the level for the reader at 3am: `Information` for something that happened, `Warning` for something odd that was handled, `Error` for a failed request, `Debug` for detail you'd only want while developing. Levels are set in configuration, never in code.
4. To trace work inside Application, start a child span with `ApplicationTelemetry.ActivitySource.StartActivity("Name")` and use the [semantic convention](https://opentelemetry.io/docs/specs/semconv/) tag names where one exists.
5. A new dependency gets its spans and metrics from its own stable instrumentation package; subscribe to its source or meter name in the presentation layer's startup. No stable package? Go without the signal and add it to the watch list.
6. To send telemetry somewhere new, add an exporter to `otel-collector.yaml`. The app's settings don't change.
7. Test a log message with `FakeLogger<T>` and a span with an `ActivityListener` that keeps only the test's own trace (`testing`).
8. To see it all, run `docker compose up -d --build` and open the Aspire dashboard on the port `docs/RUN.md` lists. Filter structured logs on any property, or open a log's trace from its trace ID.

## Example

Pattern first, then the file that shows it.

| What | Where |
| --- | --- |
| `[LoggerMessage]` methods, the use case span, its tags and the exception event | `src/Application/Common/Behaviours/LoggingBehaviour.cs` |
| The activity source name and tag names | `src/Application/Common/Telemetry` |
| Tests for the messages and the span | `tests/Application.Tests.Unit/Common/Behaviours/LoggingBehaviourTests.cs` |
| Serilog and OpenTelemetry registration | The presentation layer's startup, where it calls `AddSerilog` |
| The collector's receivers, processors and exporters | `otel-collector.yaml` |
| The `OTEL_*` settings for Docker Compose | `docker-compose.yml` |

## Don't

- Use string interpolation in a log message, call `logger.LogInformation(...)` directly, or use `Console.WriteLine`.
- Log an exception that something else will log, such as one you rethrow.
- Log or tag tokens, connection strings, passwords, ids in span names, or personal data.
- Reference Serilog, OpenTelemetry, Aspire or a vendor package from Application or Infrastructure.
- Export anywhere but OTLP, hard-code an endpoint, or point the app straight at a backend.
- Add a prerelease package, or a custom metric that repeats one the instrumentation records.
- Mark a span as an error for a validation failure or a missing entity.
- Trace the health endpoints, add a second request logger such as `UseHttpLogging`, or move the request log after the exception handler.
- Start a span with `new Activity(...)`. Use the layer's `ActivitySource`.

## Check

``` bash
dotnet test --filter "FullyQualifiedName~Telemetry|FullyQualifiedName~LoggingBehaviour"
docker compose up -d --build   # then open the dashboard and make a request
```

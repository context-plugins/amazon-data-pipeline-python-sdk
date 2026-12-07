<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_data_pipeline/apis/operations.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.activate_pipeline

- **Route**: `POST /#ActivatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def activate_pipeline(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ActivatePipelineErrorBody]`
- **Error**: `ActivatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_data_pipeline/models/enums/x_amz_target.py` |
| `ActivatePipelineErrorBody` | `amazon_data_pipeline/errors/activate_pipeline_error.py` |

### client.operations.deactivate_pipeline

- **Route**: `POST /#DeactivatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def deactivate_pipeline(x_amz_target: XAmzTargetDeactivatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeactivatePipelineErrorBody]`
- **Error**: `DeactivatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeactivatePipelineOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_deactivate_pipeline.py` |
| `DeactivatePipelineErrorBody` | `amazon_data_pipeline/errors/deactivate_pipeline_error.py` |

### client.operations.evaluate_expression

- **Route**: `POST /#EvaluateExpression`
- **Auth**: `sigv4`
- **Signature**: `def evaluate_expression(x_amz_target: XAmzTargetEvaluateExpressionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EvaluateExpressionErrorBody]`
- **Error**: `EvaluateExpressionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEvaluateExpressionOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_evaluate_expression.py` |
| `EvaluateExpressionErrorBody` | `amazon_data_pipeline/errors/evaluate_expression_error.py` |

### client.operations.poll_for_task

- **Route**: `POST /#PollForTask`
- **Auth**: `sigv4`
- **Signature**: `def poll_for_task(x_amz_target: XAmzTargetPollForTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PollForTaskErrorBody]`
- **Error**: `PollForTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPollForTaskOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_poll_for_task.py` |
| `PollForTaskErrorBody` | `amazon_data_pipeline/errors/poll_for_task_error.py` |

### client.operations.query_objects

- **Route**: `POST /#QueryObjects`
- **Auth**: `sigv4`
- **Signature**: `def query_objects(x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, QueryObjectsErrorBody]`
- **Error**: `QueryObjectsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetQueryObjectsOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_query_objects.py` |
| `QueryObjectsErrorBody` | `amazon_data_pipeline/errors/query_objects_error.py` |

### client.operations.report_task_progress

- **Route**: `POST /#ReportTaskProgress`
- **Auth**: `sigv4`
- **Signature**: `def report_task_progress(x_amz_target: XAmzTargetReportTaskProgressOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReportTaskProgressErrorBody]`
- **Error**: `ReportTaskProgressErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReportTaskProgressOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_report_task_progress.py` |
| `ReportTaskProgressErrorBody` | `amazon_data_pipeline/errors/report_task_progress_error.py` |

### client.operations.report_task_runner_heartbeat

- **Route**: `POST /#ReportTaskRunnerHeartbeat`
- **Auth**: `sigv4`
- **Signature**: `def report_task_runner_heartbeat(x_amz_target: XAmzTargetReportTaskRunnerHeartbeatOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReportTaskRunnerHeartbeatErrorBody]`
- **Error**: `ReportTaskRunnerHeartbeatErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReportTaskRunnerHeartbeatOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_report_task_runner_heartbeat.py` |
| `ReportTaskRunnerHeartbeatErrorBody` | `amazon_data_pipeline/errors/report_task_runner_heartbeat_error.py` |

### client.operations.set_status

- **Route**: `POST /#SetStatus`
- **Auth**: `sigv4`
- **Signature**: `def set_status(x_amz_target: XAmzTargetSetStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetStatusErrorBody]`
- **Error**: `SetStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetStatusOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_set_status.py` |
| `SetStatusErrorBody` | `amazon_data_pipeline/errors/set_status_error.py` |

### client.operations.set_task_status

- **Route**: `POST /#SetTaskStatus`
- **Auth**: `sigv4`
- **Signature**: `def set_task_status(x_amz_target: XAmzTargetSetTaskStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetTaskStatusErrorBody]`
- **Error**: `SetTaskStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetTaskStatusOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_set_task_status.py` |
| `SetTaskStatusErrorBody` | `amazon_data_pipeline/errors/set_task_status_error.py` |


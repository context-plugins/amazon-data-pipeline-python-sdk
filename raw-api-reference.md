# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDataPipelineClient](amazon_data_pipeline/client.py)

## Operations

> Source: [Operations](amazon_data_pipeline/apis/operations.py)

<details>
<summary><code>def activate_pipeline(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ActivatePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Validates the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass validation, activation fails. If you need to pause the pipeline to investigate an issue with a component, such as a data source or script, call DeactivatePipeline. To activate a finished pipeline, modify the end date for the pipeline and then activate it. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ActivatePipeline Content-Length: 39 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} HTTP/1.1 200 x-amzn-RequestId: ee19d5bf-074e-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 2 Date: Mon, 12 Nov 2012 17:50:53 GMT {}

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.activate_pipeline(XAmzTarget.DATA_PIPELINE_ACTIVATE_PIPELINE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivatePipelineErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.activate_pipeline(XAmzTarget.DATA_PIPELINE_ACTIVATE_PIPELINE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_data_pipeline/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [ActivatePipelineErrorBody](amazon_data_pipeline/errors/activate_pipeline_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ActivatePipelineErrorBody](amazon_data_pipeline/errors/activate_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deactivate_pipeline(x_amz_target: XAmzTargetDeactivatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeactivatePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates the specified running pipeline. The pipeline is set to the DEACTIVATING state until the deactivation process completes. To resume a deactivated pipeline, use ActivatePipeline. By default, the pipeline resumes from the last completed execution. Optionally, you can specify the date and time to resume the pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deactivate_pipeline(
    XAmzTargetDeactivatePipeline.DATA_PIPELINE_DEACTIVATE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivatePipelineErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deactivate_pipeline(
    XAmzTargetDeactivatePipeline.DATA_PIPELINE_DEACTIVATE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeactivatePipelineOrStr](amazon_data_pipeline/models/enums/x_amz_target_deactivate_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [DeactivatePipelineErrorBody](amazon_data_pipeline/errors/deactivate_pipeline_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeactivatePipelineErrorBody](amazon_data_pipeline/errors/deactivate_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def evaluate_expression(x_amz_target: XAmzTargetEvaluateExpressionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EvaluateExpressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Task runners call EvaluateExpression to evaluate a string in the context of the specified object. For example, a task runner can evaluate SQL queries stored in Amazon S3. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 164 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-08785951KAKJEXAMPLE", "objectId": "Schedule", "expression": "Transform started at #{startDateTime} and finished at #{endDateTime}"} x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 103 Date: Mon, 12 Nov 2012 17:50:53 GMT {"evaluatedExpression": "Transform started at 2012-12-12T00:00:00 and finished at 2012-12-21T18:00:00"}

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.evaluate_expression(
    XAmzTargetEvaluateExpression.DATA_PIPELINE_EVALUATE_EXPRESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EvaluateExpressionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.evaluate_expression(
    XAmzTargetEvaluateExpression.DATA_PIPELINE_EVALUATE_EXPRESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EvaluateExpressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEvaluateExpressionOrStr](amazon_data_pipeline/models/enums/x_amz_target_evaluate_expression.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [EvaluateExpressionErrorBody](amazon_data_pipeline/errors/evaluate_expression_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EvaluateExpressionErrorBody](amazon_data_pipeline/errors/evaluate_expression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def poll_for_task(x_amz_target: XAmzTargetPollForTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PollForTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Task runners call PollForTask to receive a task to perform from AWS Data Pipeline. The task runner specifies which tasks it can perform by setting a value for the workerGroup parameter. The task returned can come from any of the pipelines that match the workerGroup value passed in by the task runner and that was launched using the IAM user credentials specified by the task runner. If tasks are ready in the work queue, PollForTask returns a response immediately. If no tasks are available in the queue, PollForTask uses long-polling and holds on to a poll connection for up to a 90 seconds, during which time the first newly scheduled task is handed to the task runner. To accomodate this, set the socket timeout in your task runner to 90 seconds. The task runner should not call PollForTask again on the same workerGroup until it receives a response, and this can take up to 90 seconds. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PollForTask Content-Length: 59 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"workerGroup": "MyworkerGroup", "hostname": "example.com"} x-amzn-RequestId: 41c71

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.poll_for_task(XAmzTargetPollForTask.DATA_PIPELINE_POLL_FOR_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PollForTaskErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.poll_for_task(
    XAmzTargetPollForTask.DATA_PIPELINE_POLL_FOR_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PollForTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPollForTaskOrStr](amazon_data_pipeline/models/enums/x_amz_target_poll_for_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [PollForTaskErrorBody](amazon_data_pipeline/errors/poll_for_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PollForTaskErrorBody](amazon_data_pipeline/errors/poll_for_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query_objects(x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, QueryObjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queries the specified pipeline for the names of objects that match the specified set of conditions. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.QueryObjects Content-Length: 123 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "query": {"selectors": [ ] }, "sphere": "INSTANCE", "marker": "", "limit": 10} x-amzn-RequestId: 14d704c1-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 72 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "ids": ["@SayHello_1_2012-09-25T17:00:00"] }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.query_objects(XAmzTargetQueryObjects.DATA_PIPELINE_QUERY_OBJECTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryObjectsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.query_objects(
    XAmzTargetQueryObjects.DATA_PIPELINE_QUERY_OBJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryObjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetQueryObjectsOrStr](amazon_data_pipeline/models/enums/x_amz_target_query_objects.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [QueryObjectsErrorBody](amazon_data_pipeline/errors/query_objects_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[QueryObjectsErrorBody](amazon_data_pipeline/errors/query_objects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def report_task_progress(x_amz_target: XAmzTargetReportTaskProgressOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReportTaskProgressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Task runners call ReportTaskProgress when assigned a task to acknowledge that it has the task. If the web service does not receive this acknowledgement within 2 minutes, it assigns the task in a subsequent PollForTask call. After this initial acknowledgement, the task runner only needs to report progress every 15 minutes to maintain its ownership of the task. You can change this reporting time from 15 minutes by specifying a reportProgressTimeout field in your pipeline. If a task runner does not report its status after 5 minutes, AWS Data Pipeline assumes that the task runner is unable to process the task and reassigns the task in a subsequent response to PollForTask. Task runners should call ReportTaskProgress every 60 seconds. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskProgress Content-Length: 832 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId": "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUee

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.report_task_progress(
    XAmzTargetReportTaskProgress.DATA_PIPELINE_REPORT_TASK_PROGRESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReportTaskProgressErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.report_task_progress(
    XAmzTargetReportTaskProgress.DATA_PIPELINE_REPORT_TASK_PROGRESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReportTaskProgressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReportTaskProgressOrStr](amazon_data_pipeline/models/enums/x_amz_target_report_task_progress.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [ReportTaskProgressErrorBody](amazon_data_pipeline/errors/report_task_progress_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReportTaskProgressErrorBody](amazon_data_pipeline/errors/report_task_progress_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def report_task_runner_heartbeat(x_amz_target: XAmzTargetReportTaskRunnerHeartbeatOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReportTaskRunnerHeartbeatErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Task runners call ReportTaskRunnerHeartbeat every 15 minutes to indicate that they are operational. If the AWS Data Pipeline Task Runner is launched on a resource managed by AWS Data Pipeline, the web service can use this call to detect when the task runner application has failed and restart a new instance. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskRunnerHeartbeat Content-Length: 84 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskrunnerId": "1234567890", "workerGroup": "wg-12345", "hostname": "example.com"} Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 20 Date: Mon, 12 Nov 2012 17:50:53 GMT {"terminate": false}

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.report_task_runner_heartbeat(
    XAmzTargetReportTaskRunnerHeartbeat.DATA_PIPELINE_REPORT_TASK_RUNNER_HEARTBEAT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReportTaskRunnerHeartbeatErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.report_task_runner_heartbeat(
    XAmzTargetReportTaskRunnerHeartbeat.DATA_PIPELINE_REPORT_TASK_RUNNER_HEARTBEAT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReportTaskRunnerHeartbeatErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReportTaskRunnerHeartbeatOrStr](amazon_data_pipeline/models/enums/x_amz_target_report_task_runner_heartbeat.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [ReportTaskRunnerHeartbeatErrorBody](amazon_data_pipeline/errors/report_task_runner_heartbeat_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReportTaskRunnerHeartbeatErrorBody](amazon_data_pipeline/errors/report_task_runner_heartbeat_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_status(x_amz_target: XAmzTargetSetStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests that the status of the specified physical or logical pipeline objects be updated in the specified pipeline. This update might not occur immediately, but is eventually consistent. The status that can be set depends on the type of object (for example, DataNode or Activity). You cannot perform this operation on FINISHED pipelines and attempting to do so returns InvalidRequestException. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetStatus Content-Length: 100 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-0634701J7KEXAMPLE", "objectIds": ["o-08600941GHJWMBR9E2"], "status": "pause"} x-amzn-RequestId: e83b8ab7-076a-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_status(XAmzTargetSetStatus.DATA_PIPELINE_SET_STATUS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_status(XAmzTargetSetStatus.DATA_PIPELINE_SET_STATUS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetStatusOrStr](amazon_data_pipeline/models/enums/x_amz_target_set_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [SetStatusErrorBody](amazon_data_pipeline/errors/set_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetStatusErrorBody](amazon_data_pipeline/errors/set_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_task_status(x_amz_target: XAmzTargetSetTaskStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetTaskStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Task runners call SetTaskStatus to notify AWS Data Pipeline that a task is completed and provide information about the final status. A task runner makes this call regardless of whether the task was sucessful. A task runner does not need to call SetTaskStatus for tasks that are canceled by the web service during a call to ReportTaskProgress. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetTaskStatus Content-Length: 847 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId": "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUeepwUOFOuRLS6JVtZoYwpF56E+Yfk1IcGpFOvCZ01B4Bkuu7x3J+MD/j6kJgZLAgbCJQtI3eiW3kdGmX0p0I2BdY1ZsX6b4UiSvM3OMj6NEHJCJL4E0ZfitnhCoe24Kvjo6C2hFbZq+ei/HPgSXBQMSagkr4vS9c0ChzxH2+LNYvec6bY4kymkaZI1dvOzmpa0FcnGf5AjSK4GpsViZ/ujz6zxFv81qBXzjF0/4M1775rjV1VUdyKaixiA/sJiACNezqZqETidp8d24BDPRhGsj6pBCrnelqGFrk/gXEXUsJ+xwMifRC8UVwiKekpAvHUywVk7Ku4jH/n3i2VoLRP6FXwpUbelu34iiZ9czpXyLtyPKwxa87dlrnRVURwkcVjOt2Mcrcaqe+cbWHvNR

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_task_status(XAmzTargetSetTaskStatus.DATA_PIPELINE_SET_TASK_STATUS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTaskStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_task_status(
    XAmzTargetSetTaskStatus.DATA_PIPELINE_SET_TASK_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTaskStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetTaskStatusOrStr](amazon_data_pipeline/models/enums/x_amz_target_set_task_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [SetTaskStatusErrorBody](amazon_data_pipeline/errors/set_task_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetTaskStatusErrorBody](amazon_data_pipeline/errors/set_task_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PipelineObjects

> Source: [PipelineObjects](amazon_data_pipeline/apis/pipeline_objects.py)

<details>
<summary><code>def get_pipeline_definition(x_amz_target: XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPipelineDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the definition of the specified pipeline. You can call GetPipelineDefinition to retrieve the pipeline definition that you provided using PutPipelineDefinition. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.GetPipelineDefinition Content-Length: 40 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId: e28309e5-0776-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length: 890 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineObjects": [ {"fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ], "id": "Default", "name": "Default"}, {"fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ], "id": "Schedule", "name": "Schedule"}, {"fields": [ {"key": "schedule", "refValue": "Schedule"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "type", "stringValue": "ShellCommandActivity"} ], "id

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipeline_objects.with_raw_response.get_pipeline_definition(
    XAmzTargetAwsDataPipelinePipelineObjectsApi.DATA_PIPELINE_GET_PIPELINE_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineDefinitionErrorBody
```

**Async**

```python
result = await async_client.pipeline_objects.with_raw_response.get_pipeline_definition(
    XAmzTargetAwsDataPipelinePipelineObjectsApi.DATA_PIPELINE_GET_PIPELINE_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr](amazon_data_pipeline/models/enums/x_amz_target_aws_data_pipeline_pipeline_objects_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [GetPipelineDefinitionErrorBody](amazon_data_pipeline/errors/get_pipeline_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPipelineDefinitionErrorBody](amazon_data_pipeline/errors/get_pipeline_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_pipeline_definition(x_amz_target: XAmzTargetPutPipelineDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutPipelineDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tasks, schedules, and preconditions to the specified pipeline. You can use PutPipelineDefinition to populate a new pipeline. PutPipelineDefinition also validates the configuration as it adds it to the pipeline. Changes to the pipeline are saved unless one of the following three validation errors exists in the pipeline. An object is missing a name or identifier field. A string or reference field is empty. The number of objects in the pipeline exceeds the maximum allowed objects. The pipeline is in a FINISHED state. Pipeline object definitions are passed to the PutPipelineDefinition action and returned by the GetPipelineDefinition action. Example 1 This example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PutPipelineDefinition Content-Length: 914 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-0937003356ZJEXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [ {"key": "sta

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipeline_objects.with_raw_response.put_pipeline_definition(
    XAmzTargetPutPipelineDefinition.DATA_PIPELINE_PUT_PIPELINE_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPipelineDefinitionErrorBody
```

**Async**

```python
result = await async_client.pipeline_objects.with_raw_response.put_pipeline_definition(
    XAmzTargetPutPipelineDefinition.DATA_PIPELINE_PUT_PIPELINE_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPipelineDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutPipelineDefinitionOrStr](amazon_data_pipeline/models/enums/x_amz_target_put_pipeline_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [PutPipelineDefinitionErrorBody](amazon_data_pipeline/errors/put_pipeline_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutPipelineDefinitionErrorBody](amazon_data_pipeline/errors/put_pipeline_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_pipeline_definition(x_amz_target: XAmzTargetValidatePipelineDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ValidatePipelineDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Validates the specified pipeline definition to ensure that it is well formed and can be run without error. Example 1 This example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ValidatePipelineDefinition Content-Length: 936 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [ {"key": "workerGroup", "stringValue": "MyworkerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] }, {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule", "refValue": "Schedule"} ] } ] } x-amzn-RequestId: 92c9f347-0776-11e2-8a14-21bb8a1f50ef Content-Type: application

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipeline_objects.with_raw_response.validate_pipeline_definition(
    XAmzTargetValidatePipelineDefinition.DATA_PIPELINE_VALIDATE_PIPELINE_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePipelineDefinitionErrorBody
```

**Async**

```python
result = await async_client.pipeline_objects.with_raw_response.validate_pipeline_definition(
    XAmzTargetValidatePipelineDefinition.DATA_PIPELINE_VALIDATE_PIPELINE_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePipelineDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetValidatePipelineDefinitionOrStr](amazon_data_pipeline/models/enums/x_amz_target_validate_pipeline_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [ValidatePipelineDefinitionErrorBody](amazon_data_pipeline/errors/validate_pipeline_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ValidatePipelineDefinitionErrorBody](amazon_data_pipeline/errors/validate_pipeline_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PipelineRuns

> Source: [PipelineRuns](amazon_data_pipeline/apis/pipeline_runs.py)

<details>
<summary><code>def activate_pipeline2(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ActivatePipeline2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Validates the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass validation, activation fails. If you need to pause the pipeline to investigate an issue with a component, such as a data source or script, call DeactivatePipeline. To activate a finished pipeline, modify the end date for the pipeline and then activate it. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ActivatePipeline Content-Length: 39 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} HTTP/1.1 200 x-amzn-RequestId: ee19d5bf-074e-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 2 Date: Mon, 12 Nov 2012 17:50:53 GMT {}

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipeline_runs.with_raw_response.activate_pipeline2(XAmzTarget.DATA_PIPELINE_ACTIVATE_PIPELINE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivatePipeline2ErrorBody
```

**Async**

```python
result = await async_client.pipeline_runs.with_raw_response.activate_pipeline2(
    XAmzTarget.DATA_PIPELINE_ACTIVATE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivatePipeline2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_data_pipeline/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [ActivatePipeline2ErrorBody](amazon_data_pipeline/errors/activate_pipeline2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ActivatePipeline2ErrorBody](amazon_data_pipeline/errors/activate_pipeline2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deactivate_pipeline2(x_amz_target: XAmzTargetDeactivatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeactivatePipeline2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates the specified running pipeline. The pipeline is set to the DEACTIVATING state until the deactivation process completes. To resume a deactivated pipeline, use ActivatePipeline. By default, the pipeline resumes from the last completed execution. Optionally, you can specify the date and time to resume the pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipeline_runs.with_raw_response.deactivate_pipeline2(
    XAmzTargetDeactivatePipeline.DATA_PIPELINE_DEACTIVATE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivatePipeline2ErrorBody
```

**Async**

```python
result = await async_client.pipeline_runs.with_raw_response.deactivate_pipeline2(
    XAmzTargetDeactivatePipeline.DATA_PIPELINE_DEACTIVATE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivatePipeline2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeactivatePipelineOrStr](amazon_data_pipeline/models/enums/x_amz_target_deactivate_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [DeactivatePipeline2ErrorBody](amazon_data_pipeline/errors/deactivate_pipeline2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeactivatePipeline2ErrorBody](amazon_data_pipeline/errors/deactivate_pipeline2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_objects(x_amz_target: XAmzTargetDescribeObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeObjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the object definitions for a set of objects associated with the pipeline. Object definitions are composed of a set of fields that define the properties of the object. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribeObjects Content-Length: 98 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "objectIds": ["Schedule"], "evaluateExpressions": true} x-amzn-RequestId: 4c18ea5d-0777-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length: 1488 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "pipelineObjects": [ {"fields": [ {"key": "startDateTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "parent", "refValue": "Default"}, {"key": "@sphere", "stringValue": "COMPONENT"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-12-21T18:00:00"}, {"key": "@version", "stringValue": "1"}, {"key": "@status", "stringValue": "PENDING"}, {"key": "@pipelineId", "stringValue": "df-06372391ZG65EXAMPLE"} ], "id": "Schedule", "name": "Sch

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipeline_runs.with_raw_response.describe_objects(
    XAmzTargetDescribeObjects.DATA_PIPELINE_DESCRIBE_OBJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeObjectsErrorBody
```

**Async**

```python
result = await async_client.pipeline_runs.with_raw_response.describe_objects(
    XAmzTargetDescribeObjects.DATA_PIPELINE_DESCRIBE_OBJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeObjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeObjectsOrStr](amazon_data_pipeline/models/enums/x_amz_target_describe_objects.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [DescribeObjectsErrorBody](amazon_data_pipeline/errors/describe_objects_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeObjectsErrorBody](amazon_data_pipeline/errors/describe_objects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query_objects2(x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, QueryObjects2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queries the specified pipeline for the names of objects that match the specified set of conditions. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.QueryObjects Content-Length: 123 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "query": {"selectors": [ ] }, "sphere": "INSTANCE", "marker": "", "limit": 10} x-amzn-RequestId: 14d704c1-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 72 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "ids": ["@SayHello_1_2012-09-25T17:00:00"] }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipeline_runs.with_raw_response.query_objects2(XAmzTargetQueryObjects.DATA_PIPELINE_QUERY_OBJECTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryObjects2ErrorBody
```

**Async**

```python
result = await async_client.pipeline_runs.with_raw_response.query_objects2(
    XAmzTargetQueryObjects.DATA_PIPELINE_QUERY_OBJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryObjects2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetQueryObjectsOrStr](amazon_data_pipeline/models/enums/x_amz_target_query_objects.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [QueryObjects2ErrorBody](amazon_data_pipeline/errors/query_objects2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[QueryObjects2ErrorBody](amazon_data_pipeline/errors/query_objects2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Pipelines

> Source: [Pipelines](amazon_data_pipeline/apis/pipelines.py)

<details>
<summary><code>def create_pipeline(x_amz_target: XAmzTargetAwsDataPipelinePipelinesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new, empty pipeline. Use PutPipelineDefinition to populate the pipeline. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.CreatePipeline Content-Length: 91 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"name": "myPipeline", "uniqueId": "123456789", "description": "This is my first pipeline"} HTTP/1.1 200 x-amzn-RequestId: b16911ce-0774-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 40 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineId": "df-06372391ZG65EXAMPLE"}

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipelines.with_raw_response.create_pipeline(
    XAmzTargetAwsDataPipelinePipelinesApi.DATA_PIPELINE_CREATE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipelineErrorBody
```

**Async**

```python
result = await async_client.pipelines.with_raw_response.create_pipeline(
    XAmzTargetAwsDataPipelinePipelinesApi.DATA_PIPELINE_CREATE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataPipelinePipelinesApiOrStr](amazon_data_pipeline/models/enums/x_amz_target_aws_data_pipeline_pipelines_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [CreatePipelineErrorBody](amazon_data_pipeline/errors/create_pipeline_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePipelineErrorBody](amazon_data_pipeline/errors/create_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pipeline(x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a pipeline, its pipeline definition, and its run history. AWS Data Pipeline attempts to cancel instances associated with the pipeline that are currently being processed by task runners. Deleting a pipeline cannot be undone. You cannot query or restore a deleted pipeline. To temporarily pause a pipeline instead of deleting it, call SetStatus with the status set to PAUSE on individual components. Components that are paused by SetStatus can be resumed. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DeletePipeline Content-Length: 50 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId: b7a88c81-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipelines.with_raw_response.delete_pipeline(XAmzTargetDeletePipeline.DATA_PIPELINE_DELETE_PIPELINE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipelineErrorBody
```

**Async**

```python
result = await async_client.pipelines.with_raw_response.delete_pipeline(
    XAmzTargetDeletePipeline.DATA_PIPELINE_DELETE_PIPELINE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePipelineOrStr](amazon_data_pipeline/models/enums/x_amz_target_delete_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [DeletePipelineErrorBody](amazon_data_pipeline/errors/delete_pipeline_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePipelineErrorBody](amazon_data_pipeline/errors/delete_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pipelines(x_amz_target: XAmzTargetDescribePipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePipelinesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves metadata about one or more pipelines. The information retrieved includes the name of the pipeline, the pipeline identifier, its current state, and the user account that owns the pipeline. Using account credentials, you can retrieve metadata about pipelines that you or your IAM users have created. If you are using an IAM user account, you can retrieve metadata about only those pipelines for which you have read permissions. To retrieve the full pipeline definition instead of metadata about the pipeline, call GetPipelineDefinition. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 70 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineIds": ["df-08785951KAKJEXAMPLE"] } x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 767 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineDescriptionList": [ {"description": "This is my first pipeline", "fields": [ {"key": "@pipelineState", "stringValue": "SCHEDULED"}, {"key": "description", "stringValue": "This is my first pipeline"}, {"key": "name",

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipelines.with_raw_response.describe_pipelines(
    XAmzTargetDescribePipelines.DATA_PIPELINE_DESCRIBE_PIPELINES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePipelinesErrorBody
```

**Async**

```python
result = await async_client.pipelines.with_raw_response.describe_pipelines(
    XAmzTargetDescribePipelines.DATA_PIPELINE_DESCRIBE_PIPELINES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePipelinesOrStr](amazon_data_pipeline/models/enums/x_amz_target_describe_pipelines.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [DescribePipelinesErrorBody](amazon_data_pipeline/errors/describe_pipelines_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePipelinesErrorBody](amazon_data_pipeline/errors/describe_pipelines_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipelines(x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPipelinesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the pipeline identifiers for all active pipelines that you have permission to access. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ListPipelines Content-Length: 14 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {} Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 39 Date: Mon, 12 Nov 2012 17:50:53 GMT {"PipelineIdList": [ {"id": "df-08785951KAKJEXAMPLE", "name": "MyPipeline"}, {"id": "df-08662578ISYEXAMPLE", "name": "MySecondPipeline"} ] }

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipelines.with_raw_response.list_pipelines(XAmzTargetListPipelines.DATA_PIPELINE_LIST_PIPELINES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelinesErrorBody
```

**Async**

```python
result = await async_client.pipelines.with_raw_response.list_pipelines(
    XAmzTargetListPipelines.DATA_PIPELINE_LIST_PIPELINES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPipelinesOrStr](amazon_data_pipeline/models/enums/x_amz_target_list_pipelines.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [ListPipelinesErrorBody](amazon_data_pipeline/errors/list_pipelines_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPipelinesErrorBody](amazon_data_pipeline/errors/list_pipelines_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_data_pipeline/apis/tags.py)

<details>
<summary><code>def add_tags(x_amz_target: XAmzTargetAwsDataPipelineTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or modifies tags for the specified pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.add_tags(XAmzTargetAwsDataPipelineTagsApi.DATA_PIPELINE_ADD_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.add_tags(XAmzTargetAwsDataPipelineTagsApi.DATA_PIPELINE_ADD_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataPipelineTagsApiOrStr](amazon_data_pipeline/models/enums/x_amz_target_aws_data_pipeline_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [AddTagsErrorBody](amazon_data_pipeline/errors/add_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsErrorBody](amazon_data_pipeline/errors/add_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes existing tags from the specified pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.remove_tags(XAmzTargetRemoveTags.DATA_PIPELINE_REMOVE_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.remove_tags(XAmzTargetRemoveTags.DATA_PIPELINE_REMOVE_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsOrStr](amazon_data_pipeline/models/enums/x_amz_target_remove_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_pipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_pipeline/core/results.py)&#91;None, [RemoveTagsErrorBody](amazon_data_pipeline/errors/remove_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsErrorBody](amazon_data_pipeline/errors/remove_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_pipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>


<!-- Generated file — do not edit; regenerated with the SDK. -->

# PipelineRuns — operations

Accessor: `client.pipeline_runs` · Source: `amazon_data_pipeline/apis/pipeline_runs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pipeline_runs.activate_pipeline2

- **Route**: `POST /#ActivatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def activate_pipeline2(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ActivatePipeline2ErrorBody]`
- **Error**: `ActivatePipeline2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_data_pipeline/models/enums/x_amz_target.py` |
| `ActivatePipeline2ErrorBody` | `amazon_data_pipeline/errors/activate_pipeline2_error.py` |

### client.pipeline_runs.deactivate_pipeline2

- **Route**: `POST /#DeactivatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def deactivate_pipeline2(x_amz_target: XAmzTargetDeactivatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeactivatePipeline2ErrorBody]`
- **Error**: `DeactivatePipeline2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeactivatePipelineOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_deactivate_pipeline.py` |
| `DeactivatePipeline2ErrorBody` | `amazon_data_pipeline/errors/deactivate_pipeline2_error.py` |

### client.pipeline_runs.describe_objects

- **Route**: `POST /#DescribeObjects`
- **Auth**: `sigv4`
- **Signature**: `def describe_objects(x_amz_target: XAmzTargetDescribeObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeObjectsErrorBody]`
- **Error**: `DescribeObjectsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeObjectsOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_describe_objects.py` |
| `DescribeObjectsErrorBody` | `amazon_data_pipeline/errors/describe_objects_error.py` |

### client.pipeline_runs.query_objects2

- **Route**: `POST /#QueryObjects`
- **Auth**: `sigv4`
- **Signature**: `def query_objects2(x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, QueryObjects2ErrorBody]`
- **Error**: `QueryObjects2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetQueryObjectsOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_query_objects.py` |
| `QueryObjects2ErrorBody` | `amazon_data_pipeline/errors/query_objects2_error.py` |


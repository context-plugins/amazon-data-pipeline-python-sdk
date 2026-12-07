<!-- Generated file — do not edit; regenerated with the SDK. -->

# Pipelines — operations

Accessor: `client.pipelines` · Source: `amazon_data_pipeline/apis/pipelines.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pipelines.create_pipeline

- **Route**: `POST /#CreatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def create_pipeline(x_amz_target: XAmzTargetAwsDataPipelinePipelinesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePipelineErrorBody]`
- **Error**: `CreatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataPipelinePipelinesApiOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_aws_data_pipeline_pipelines_api.py` |
| `CreatePipelineErrorBody` | `amazon_data_pipeline/errors/create_pipeline_error.py` |

### client.pipelines.delete_pipeline

- **Route**: `POST /#DeletePipeline`
- **Auth**: `sigv4`
- **Signature**: `def delete_pipeline(x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePipelineErrorBody]`
- **Error**: `DeletePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePipelineOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_delete_pipeline.py` |
| `DeletePipelineErrorBody` | `amazon_data_pipeline/errors/delete_pipeline_error.py` |

### client.pipelines.describe_pipelines

- **Route**: `POST /#DescribePipelines`
- **Auth**: `sigv4`
- **Signature**: `def describe_pipelines(x_amz_target: XAmzTargetDescribePipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePipelinesErrorBody]`
- **Error**: `DescribePipelinesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePipelinesOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_describe_pipelines.py` |
| `DescribePipelinesErrorBody` | `amazon_data_pipeline/errors/describe_pipelines_error.py` |

### client.pipelines.list_pipelines

- **Route**: `POST /#ListPipelines`
- **Auth**: `sigv4`
- **Signature**: `def list_pipelines(x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPipelinesErrorBody]`
- **Error**: `ListPipelinesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPipelinesOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_list_pipelines.py` |
| `ListPipelinesErrorBody` | `amazon_data_pipeline/errors/list_pipelines_error.py` |


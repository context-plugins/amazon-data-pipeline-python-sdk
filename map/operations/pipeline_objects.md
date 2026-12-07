<!-- Generated file — do not edit; regenerated with the SDK. -->

# PipelineObjects — operations

Accessor: `client.pipeline_objects` · Source: `amazon_data_pipeline/apis/pipeline_objects.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pipeline_objects.get_pipeline_definition

- **Route**: `POST /#GetPipelineDefinition`
- **Auth**: `sigv4`
- **Signature**: `def get_pipeline_definition(x_amz_target: XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPipelineDefinitionErrorBody]`
- **Error**: `GetPipelineDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_aws_data_pipeline_pipeline_objects_api.py` |
| `GetPipelineDefinitionErrorBody` | `amazon_data_pipeline/errors/get_pipeline_definition_error.py` |

### client.pipeline_objects.put_pipeline_definition

- **Route**: `POST /#PutPipelineDefinition`
- **Auth**: `sigv4`
- **Signature**: `def put_pipeline_definition(x_amz_target: XAmzTargetPutPipelineDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutPipelineDefinitionErrorBody]`
- **Error**: `PutPipelineDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutPipelineDefinitionOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_put_pipeline_definition.py` |
| `PutPipelineDefinitionErrorBody` | `amazon_data_pipeline/errors/put_pipeline_definition_error.py` |

### client.pipeline_objects.validate_pipeline_definition

- **Route**: `POST /#ValidatePipelineDefinition`
- **Auth**: `sigv4`
- **Signature**: `def validate_pipeline_definition(x_amz_target: XAmzTargetValidatePipelineDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ValidatePipelineDefinitionErrorBody]`
- **Error**: `ValidatePipelineDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetValidatePipelineDefinitionOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_validate_pipeline_definition.py` |
| `ValidatePipelineDefinitionErrorBody` | `amazon_data_pipeline/errors/validate_pipeline_definition_error.py` |


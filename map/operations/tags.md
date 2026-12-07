<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_data_pipeline/apis/tags.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.add_tags

- **Route**: `POST /#AddTags`
- **Auth**: `sigv4`
- **Signature**: `def add_tags(x_amz_target: XAmzTargetAwsDataPipelineTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsErrorBody]`
- **Error**: `AddTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataPipelineTagsApiOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_aws_data_pipeline_tags_api.py` |
| `AddTagsErrorBody` | `amazon_data_pipeline/errors/add_tags_error.py` |

### client.tags.remove_tags

- **Route**: `POST /#RemoveTags`
- **Auth**: `sigv4`
- **Signature**: `def remove_tags(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsErrorBody]`
- **Error**: `RemoveTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsOrStr` | `amazon_data_pipeline/models/enums/x_amz_target_remove_tags.py` |
| `RemoveTagsErrorBody` | `amazon_data_pipeline/errors/remove_tags_error.py` |


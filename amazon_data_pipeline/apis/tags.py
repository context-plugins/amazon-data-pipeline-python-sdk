from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.add_tags_error import AddTagsErrorBody, add_tags_error_mapper
from ..errors.remove_tags_error import RemoveTagsErrorBody, remove_tags_error_mapper
from ..models.enums.x_amz_target_aws_data_pipeline_tags_api import XAmzTargetAwsDataPipelineTagsApiOrStr
from ..models.enums.x_amz_target_remove_tags import XAmzTargetRemoveTagsOrStr
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def add_tags(
        self,
        x_amz_target: XAmzTargetAwsDataPipelineTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or modifies tags for the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags(x_amz_target, request_options=request_options))

    def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes existing tags from the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def add_tags(
        self,
        x_amz_target: XAmzTargetAwsDataPipelineTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or modifies tags for the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags(x_amz_target, request_options=request_options))

    async def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes existing tags from the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags(
        self,
        x_amz_target: XAmzTargetAwsDataPipelineTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds or modifies tags for the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTags"),
            headers=[
                param[XAmzTargetAwsDataPipelineTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes existing tags from the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags(
        self,
        x_amz_target: XAmzTargetAwsDataPipelineTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds or modifies tags for the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTags"),
            headers=[
                param[XAmzTargetAwsDataPipelineTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    async def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes existing tags from the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )

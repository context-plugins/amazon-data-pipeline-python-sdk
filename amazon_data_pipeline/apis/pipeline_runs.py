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
from ..errors.activate_pipeline2_error import ActivatePipeline2ErrorBody, activate_pipeline2_error_mapper
from ..errors.deactivate_pipeline2_error import DeactivatePipeline2ErrorBody, deactivate_pipeline2_error_mapper
from ..errors.describe_objects_error import DescribeObjectsErrorBody, describe_objects_error_mapper
from ..errors.query_objects2_error import QueryObjects2ErrorBody, query_objects2_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_deactivate_pipeline import XAmzTargetDeactivatePipelineOrStr
from ..models.enums.x_amz_target_describe_objects import XAmzTargetDescribeObjectsOrStr
from ..models.enums.x_amz_target_query_objects import XAmzTargetQueryObjectsOrStr
from ..server.server import Server


class PipelineRuns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PipelineRunsWithRawResponse(client, server, auth)

    def activate_pipeline2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Validates the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass
        validation, activation fails. If you need to pause the pipeline to investigate an issue with a component, such
        as a data source or script, call DeactivatePipeline. To activate a finished pipeline, modify the end date for
        the pipeline and then activate it. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.ActivatePipeline Content-Length: 39 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} HTTP/1.1 200
        x-amzn-RequestId: ee19d5bf-074e-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        2 Date: Mon, 12 Nov 2012 17:50:53 GMT {}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.activate_pipeline2(x_amz_target, request_options=request_options))

    def deactivate_pipeline2(
        self, x_amz_target: XAmzTargetDeactivatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deactivates the specified running pipeline. The pipeline is set to the DEACTIVATING state until the
        deactivation process completes. To resume a deactivated pipeline, use ActivatePipeline. By default, the pipeline
        resumes from the last completed execution. Optionally, you can specify the date and time to resume the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deactivate_pipeline2(x_amz_target, request_options=request_options))

    def describe_objects(
        self, x_amz_target: XAmzTargetDescribeObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the object definitions for a set of objects associated with the pipeline. Object definitions are
        composed of a set of fields that define the properties of the object. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribeObjects Content-Length: 98 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "objectIds": ["Schedule"], "evaluateExpressions": true}
        x-amzn-RequestId: 4c18ea5d-0777-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length:
        1488 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "pipelineObjects": [ {"fields": [ {"key":
        "startDateTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "parent", "refValue": "Default"}, {"key":
        "@sphere", "stringValue": "COMPONENT"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period",
        "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-12-21T18:00:00"}, {"key": "@version",
        "stringValue": "1"}, {"key": "@status", "stringValue": "PENDING"}, {"key": "@pipelineId", "stringValue":
        "df-06372391ZG65EXAMPLE"} ], "id": "Schedule", "name": "Sch

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_objects(x_amz_target, request_options=request_options))

    def query_objects2(
        self, x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Queries the specified pipeline for the names of objects that match the specified set of conditions. POST /
        HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.QueryObjects Content-Length: 123
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "query": {"selectors": [ ] }, "sphere": "INSTANCE", "marker": "",
        "limit": 10} x-amzn-RequestId: 14d704c1-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 72 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "ids":
        ["@SayHello_1_2012-09-25T17:00:00"] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.query_objects2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PipelineRunsWithRawResponse:
        return self._with_raw_response


class AsyncPipelineRuns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPipelineRunsWithRawResponse(client, server, auth)

    async def activate_pipeline2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Validates the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass
        validation, activation fails. If you need to pause the pipeline to investigate an issue with a component, such
        as a data source or script, call DeactivatePipeline. To activate a finished pipeline, modify the end date for
        the pipeline and then activate it. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.ActivatePipeline Content-Length: 39 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} HTTP/1.1 200
        x-amzn-RequestId: ee19d5bf-074e-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        2 Date: Mon, 12 Nov 2012 17:50:53 GMT {}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.activate_pipeline2(x_amz_target, request_options=request_options))

    async def deactivate_pipeline2(
        self,
        x_amz_target: XAmzTargetDeactivatePipelineOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates the specified running pipeline. The pipeline is set to the DEACTIVATING state until the
        deactivation process completes. To resume a deactivated pipeline, use ActivatePipeline. By default, the pipeline
        resumes from the last completed execution. Optionally, you can specify the date and time to resume the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.deactivate_pipeline2(x_amz_target, request_options=request_options))

    async def describe_objects(
        self, x_amz_target: XAmzTargetDescribeObjectsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets the object definitions for a set of objects associated with the pipeline. Object definitions are
        composed of a set of fields that define the properties of the object. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribeObjects Content-Length: 98 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "objectIds": ["Schedule"], "evaluateExpressions": true}
        x-amzn-RequestId: 4c18ea5d-0777-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length:
        1488 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "pipelineObjects": [ {"fields": [ {"key":
        "startDateTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "parent", "refValue": "Default"}, {"key":
        "@sphere", "stringValue": "COMPONENT"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period",
        "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-12-21T18:00:00"}, {"key": "@version",
        "stringValue": "1"}, {"key": "@status", "stringValue": "PENDING"}, {"key": "@pipelineId", "stringValue":
        "df-06372391ZG65EXAMPLE"} ], "id": "Schedule", "name": "Sch

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_objects(x_amz_target, request_options=request_options))

    async def query_objects2(
        self, x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Queries the specified pipeline for the names of objects that match the specified set of conditions. POST /
        HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.QueryObjects Content-Length: 123
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "query": {"selectors": [ ] }, "sphere": "INSTANCE", "marker": "",
        "limit": 10} x-amzn-RequestId: 14d704c1-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 72 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "ids":
        ["@SayHello_1_2012-09-25T17:00:00"] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.query_objects2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPipelineRunsWithRawResponse:
        return self._with_raw_response


class PipelineRunsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def activate_pipeline2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ActivatePipeline2ErrorBody]:
        """Validates the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass
        validation, activation fails. If you need to pause the pipeline to investigate an issue with a component, such
        as a data source or script, call DeactivatePipeline. To activate a finished pipeline, modify the end date for
        the pipeline and then activate it. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.ActivatePipeline Content-Length: 39 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} HTTP/1.1 200
        x-amzn-RequestId: ee19d5bf-074e-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        2 Date: Mon, 12 Nov 2012 17:50:53 GMT {}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ActivatePipeline"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=activate_pipeline2_error_mapper,
            request_options=request_options,
        )

    def deactivate_pipeline2(
        self, x_amz_target: XAmzTargetDeactivatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeactivatePipeline2ErrorBody]:
        """Deactivates the specified running pipeline. The pipeline is set to the DEACTIVATING state until the
        deactivation process completes. To resume a deactivated pipeline, use ActivatePipeline. By default, the pipeline
        resumes from the last completed execution. Optionally, you can specify the date and time to resume the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeactivatePipeline"),
            headers=[
                param[XAmzTargetDeactivatePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deactivate_pipeline2_error_mapper,
            request_options=request_options,
        )

    def describe_objects(
        self, x_amz_target: XAmzTargetDescribeObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeObjectsErrorBody]:
        """Gets the object definitions for a set of objects associated with the pipeline. Object definitions are
        composed of a set of fields that define the properties of the object. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribeObjects Content-Length: 98 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "objectIds": ["Schedule"], "evaluateExpressions": true}
        x-amzn-RequestId: 4c18ea5d-0777-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length:
        1488 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "pipelineObjects": [ {"fields": [ {"key":
        "startDateTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "parent", "refValue": "Default"}, {"key":
        "@sphere", "stringValue": "COMPONENT"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period",
        "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-12-21T18:00:00"}, {"key": "@version",
        "stringValue": "1"}, {"key": "@status", "stringValue": "PENDING"}, {"key": "@pipelineId", "stringValue":
        "df-06372391ZG65EXAMPLE"} ], "id": "Schedule", "name": "Sch

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeObjects"),
            headers=[
                param[XAmzTargetDescribeObjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_objects_error_mapper,
            request_options=request_options,
        )

    def query_objects2(
        self, x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryObjects2ErrorBody]:
        """Queries the specified pipeline for the names of objects that match the specified set of conditions. POST /
        HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.QueryObjects Content-Length: 123
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "query": {"selectors": [ ] }, "sphere": "INSTANCE", "marker": "",
        "limit": 10} x-amzn-RequestId: 14d704c1-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 72 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "ids":
        ["@SayHello_1_2012-09-25T17:00:00"] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#QueryObjects"),
            headers=[
                param[XAmzTargetQueryObjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=query_objects2_error_mapper,
            request_options=request_options,
        )


class AsyncPipelineRunsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def activate_pipeline2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ActivatePipeline2ErrorBody]:
        """Validates the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass
        validation, activation fails. If you need to pause the pipeline to investigate an issue with a component, such
        as a data source or script, call DeactivatePipeline. To activate a finished pipeline, modify the end date for
        the pipeline and then activate it. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.ActivatePipeline Content-Length: 39 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} HTTP/1.1 200
        x-amzn-RequestId: ee19d5bf-074e-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        2 Date: Mon, 12 Nov 2012 17:50:53 GMT {}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ActivatePipeline"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=activate_pipeline2_error_mapper,
            request_options=request_options,
        )

    async def deactivate_pipeline2(
        self,
        x_amz_target: XAmzTargetDeactivatePipelineOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivatePipeline2ErrorBody]:
        """Deactivates the specified running pipeline. The pipeline is set to the DEACTIVATING state until the
        deactivation process completes. To resume a deactivated pipeline, use ActivatePipeline. By default, the pipeline
        resumes from the last completed execution. Optionally, you can specify the date and time to resume the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeactivatePipeline"),
            headers=[
                param[XAmzTargetDeactivatePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deactivate_pipeline2_error_mapper,
            request_options=request_options,
        )

    async def describe_objects(
        self, x_amz_target: XAmzTargetDescribeObjectsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeObjectsErrorBody]:
        """Gets the object definitions for a set of objects associated with the pipeline. Object definitions are
        composed of a set of fields that define the properties of the object. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribeObjects Content-Length: 98 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "objectIds": ["Schedule"], "evaluateExpressions": true}
        x-amzn-RequestId: 4c18ea5d-0777-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length:
        1488 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "pipelineObjects": [ {"fields": [ {"key":
        "startDateTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "parent", "refValue": "Default"}, {"key":
        "@sphere", "stringValue": "COMPONENT"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period",
        "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-12-21T18:00:00"}, {"key": "@version",
        "stringValue": "1"}, {"key": "@status", "stringValue": "PENDING"}, {"key": "@pipelineId", "stringValue":
        "df-06372391ZG65EXAMPLE"} ], "id": "Schedule", "name": "Sch

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeObjects"),
            headers=[
                param[XAmzTargetDescribeObjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_objects_error_mapper,
            request_options=request_options,
        )

    async def query_objects2(
        self, x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryObjects2ErrorBody]:
        """Queries the specified pipeline for the names of objects that match the specified set of conditions. POST /
        HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.QueryObjects Content-Length: 123
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "query": {"selectors": [ ] }, "sphere": "INSTANCE", "marker": "",
        "limit": 10} x-amzn-RequestId: 14d704c1-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 72 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "ids":
        ["@SayHello_1_2012-09-25T17:00:00"] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#QueryObjects"),
            headers=[
                param[XAmzTargetQueryObjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=query_objects2_error_mapper,
            request_options=request_options,
        )

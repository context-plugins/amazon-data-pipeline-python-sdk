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
from ..errors.create_pipeline_error import CreatePipelineErrorBody, create_pipeline_error_mapper
from ..errors.delete_pipeline_error import DeletePipelineErrorBody, delete_pipeline_error_mapper
from ..errors.describe_pipelines_error import DescribePipelinesErrorBody, describe_pipelines_error_mapper
from ..errors.list_pipelines_error import ListPipelinesErrorBody, list_pipelines_error_mapper
from ..models.enums.x_amz_target_aws_data_pipeline_pipelines_api import XAmzTargetAwsDataPipelinePipelinesApiOrStr
from ..models.enums.x_amz_target_delete_pipeline import XAmzTargetDeletePipelineOrStr
from ..models.enums.x_amz_target_describe_pipelines import XAmzTargetDescribePipelinesOrStr
from ..models.enums.x_amz_target_list_pipelines import XAmzTargetListPipelinesOrStr
from ..server.server import Server


class Pipelines:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PipelinesWithRawResponse(client, server, auth)

    def create_pipeline(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelinesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new, empty pipeline. Use PutPipelineDefinition to populate the pipeline. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.CreatePipeline Content-Length: 91 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"name": "myPipeline", "uniqueId": "123456789", "description": "This is my first pipeline"} HTTP/1.1 200
        x-amzn-RequestId: b16911ce-0774-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        40 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineId": "df-06372391ZG65EXAMPLE"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_pipeline(x_amz_target, request_options=request_options))

    def delete_pipeline(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a pipeline, its pipeline definition, and its run history. AWS Data Pipeline attempts to cancel
        instances associated with the pipeline that are currently being processed by task runners. Deleting a pipeline
        cannot be undone. You cannot query or restore a deleted pipeline. To temporarily pause a pipeline instead of
        deleting it, call SetStatus with the status set to PAUSE on individual components. Components that are paused by
        SetStatus can be resumed. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.DeletePipeline Content-Length: 50 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId:
        b7a88c81-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12
        Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_pipeline(x_amz_target, request_options=request_options))

    def describe_pipelines(
        self, x_amz_target: XAmzTargetDescribePipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves metadata about one or more pipelines. The information retrieved includes the name of the pipeline,
        the pipeline identifier, its current state, and the user account that owns the pipeline. Using account
        credentials, you can retrieve metadata about pipelines that you or your IAM users have created. If you are using
        an IAM user account, you can retrieve metadata about only those pipelines for which you have read permissions.
        To retrieve the full pipeline definition instead of metadata about the pipeline, call GetPipelineDefinition.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines
        Content-Length: 70 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT
        Authorization: AuthParams {"pipelineIds": ["df-08785951KAKJEXAMPLE"] } x-amzn-RequestId:
        02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 767 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"pipelineDescriptionList": [ {"description": "This is my first pipeline", "fields": [
        {"key": "@pipelineState", "stringValue": "SCHEDULED"}, {"key": "description", "stringValue": "This is my first
        pipeline"}, {"key": "name",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_pipelines(x_amz_target, request_options=request_options))

    def list_pipelines(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the pipeline identifiers for all active pipelines that you have permission to access. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ListPipelines Content-Length: 14 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {}
        Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 39 Date: Mon, 12 Nov 2012 17:50:53 GMT {"PipelineIdList": [ {"id": "df-08785951KAKJEXAMPLE",
        "name": "MyPipeline"}, {"id": "df-08662578ISYEXAMPLE", "name": "MySecondPipeline"} ] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_pipelines(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PipelinesWithRawResponse:
        return self._with_raw_response


class AsyncPipelines:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPipelinesWithRawResponse(client, server, auth)

    async def create_pipeline(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelinesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new, empty pipeline. Use PutPipelineDefinition to populate the pipeline. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.CreatePipeline Content-Length: 91 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"name": "myPipeline", "uniqueId": "123456789", "description": "This is my first pipeline"} HTTP/1.1 200
        x-amzn-RequestId: b16911ce-0774-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        40 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineId": "df-06372391ZG65EXAMPLE"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_pipeline(x_amz_target, request_options=request_options))

    async def delete_pipeline(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a pipeline, its pipeline definition, and its run history. AWS Data Pipeline attempts to cancel
        instances associated with the pipeline that are currently being processed by task runners. Deleting a pipeline
        cannot be undone. You cannot query or restore a deleted pipeline. To temporarily pause a pipeline instead of
        deleting it, call SetStatus with the status set to PAUSE on individual components. Components that are paused by
        SetStatus can be resumed. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.DeletePipeline Content-Length: 50 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId:
        b7a88c81-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12
        Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_pipeline(x_amz_target, request_options=request_options))

    async def describe_pipelines(
        self,
        x_amz_target: XAmzTargetDescribePipelinesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves metadata about one or more pipelines. The information retrieved includes the name of the pipeline,
        the pipeline identifier, its current state, and the user account that owns the pipeline. Using account
        credentials, you can retrieve metadata about pipelines that you or your IAM users have created. If you are using
        an IAM user account, you can retrieve metadata about only those pipelines for which you have read permissions.
        To retrieve the full pipeline definition instead of metadata about the pipeline, call GetPipelineDefinition.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines
        Content-Length: 70 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT
        Authorization: AuthParams {"pipelineIds": ["df-08785951KAKJEXAMPLE"] } x-amzn-RequestId:
        02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 767 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"pipelineDescriptionList": [ {"description": "This is my first pipeline", "fields": [
        {"key": "@pipelineState", "stringValue": "SCHEDULED"}, {"key": "description", "stringValue": "This is my first
        pipeline"}, {"key": "name",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_pipelines(x_amz_target, request_options=request_options))

    async def list_pipelines(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the pipeline identifiers for all active pipelines that you have permission to access. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ListPipelines Content-Length: 14 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {}
        Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 39 Date: Mon, 12 Nov 2012 17:50:53 GMT {"PipelineIdList": [ {"id": "df-08785951KAKJEXAMPLE",
        "name": "MyPipeline"}, {"id": "df-08662578ISYEXAMPLE", "name": "MySecondPipeline"} ] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_pipelines(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPipelinesWithRawResponse:
        return self._with_raw_response


class PipelinesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_pipeline(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelinesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePipelineErrorBody]:
        """Creates a new, empty pipeline. Use PutPipelineDefinition to populate the pipeline. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.CreatePipeline Content-Length: 91 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"name": "myPipeline", "uniqueId": "123456789", "description": "This is my first pipeline"} HTTP/1.1 200
        x-amzn-RequestId: b16911ce-0774-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        40 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineId": "df-06372391ZG65EXAMPLE"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePipeline"),
            headers=[
                param[XAmzTargetAwsDataPipelinePipelinesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_pipeline_error_mapper,
            request_options=request_options,
        )

    def delete_pipeline(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePipelineErrorBody]:
        """Deletes a pipeline, its pipeline definition, and its run history. AWS Data Pipeline attempts to cancel
        instances associated with the pipeline that are currently being processed by task runners. Deleting a pipeline
        cannot be undone. You cannot query or restore a deleted pipeline. To temporarily pause a pipeline instead of
        deleting it, call SetStatus with the status set to PAUSE on individual components. Components that are paused by
        SetStatus can be resumed. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.DeletePipeline Content-Length: 50 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId:
        b7a88c81-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12
        Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePipeline"),
            headers=[
                param[XAmzTargetDeletePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_pipeline_error_mapper,
            request_options=request_options,
        )

    def describe_pipelines(
        self, x_amz_target: XAmzTargetDescribePipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribePipelinesErrorBody]:
        """Retrieves metadata about one or more pipelines. The information retrieved includes the name of the pipeline,
        the pipeline identifier, its current state, and the user account that owns the pipeline. Using account
        credentials, you can retrieve metadata about pipelines that you or your IAM users have created. If you are using
        an IAM user account, you can retrieve metadata about only those pipelines for which you have read permissions.
        To retrieve the full pipeline definition instead of metadata about the pipeline, call GetPipelineDefinition.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines
        Content-Length: 70 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT
        Authorization: AuthParams {"pipelineIds": ["df-08785951KAKJEXAMPLE"] } x-amzn-RequestId:
        02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 767 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"pipelineDescriptionList": [ {"description": "This is my first pipeline", "fields": [
        {"key": "@pipelineState", "stringValue": "SCHEDULED"}, {"key": "description", "stringValue": "This is my first
        pipeline"}, {"key": "name",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePipelines"),
            headers=[
                param[XAmzTargetDescribePipelinesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_pipelines_error_mapper,
            request_options=request_options,
        )

    def list_pipelines(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPipelinesErrorBody]:
        """Lists the pipeline identifiers for all active pipelines that you have permission to access. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ListPipelines Content-Length: 14 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {}
        Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 39 Date: Mon, 12 Nov 2012 17:50:53 GMT {"PipelineIdList": [ {"id": "df-08785951KAKJEXAMPLE",
        "name": "MyPipeline"}, {"id": "df-08662578ISYEXAMPLE", "name": "MySecondPipeline"} ] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPipelines"),
            headers=[
                param[XAmzTargetListPipelinesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_pipelines_error_mapper,
            request_options=request_options,
        )


class AsyncPipelinesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_pipeline(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelinesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePipelineErrorBody]:
        """Creates a new, empty pipeline. Use PutPipelineDefinition to populate the pipeline. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.CreatePipeline Content-Length: 91 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"name": "myPipeline", "uniqueId": "123456789", "description": "This is my first pipeline"} HTTP/1.1 200
        x-amzn-RequestId: b16911ce-0774-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        40 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineId": "df-06372391ZG65EXAMPLE"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePipeline"),
            headers=[
                param[XAmzTargetAwsDataPipelinePipelinesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_pipeline_error_mapper,
            request_options=request_options,
        )

    async def delete_pipeline(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePipelineErrorBody]:
        """Deletes a pipeline, its pipeline definition, and its run history. AWS Data Pipeline attempts to cancel
        instances associated with the pipeline that are currently being processed by task runners. Deleting a pipeline
        cannot be undone. You cannot query or restore a deleted pipeline. To temporarily pause a pipeline instead of
        deleting it, call SetStatus with the status set to PAUSE on individual components. Components that are paused by
        SetStatus can be resumed. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.DeletePipeline Content-Length: 50 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId:
        b7a88c81-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12
        Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePipeline"),
            headers=[
                param[XAmzTargetDeletePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_pipeline_error_mapper,
            request_options=request_options,
        )

    async def describe_pipelines(
        self,
        x_amz_target: XAmzTargetDescribePipelinesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePipelinesErrorBody]:
        """Retrieves metadata about one or more pipelines. The information retrieved includes the name of the pipeline,
        the pipeline identifier, its current state, and the user account that owns the pipeline. Using account
        credentials, you can retrieve metadata about pipelines that you or your IAM users have created. If you are using
        an IAM user account, you can retrieve metadata about only those pipelines for which you have read permissions.
        To retrieve the full pipeline definition instead of metadata about the pipeline, call GetPipelineDefinition.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines
        Content-Length: 70 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT
        Authorization: AuthParams {"pipelineIds": ["df-08785951KAKJEXAMPLE"] } x-amzn-RequestId:
        02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 767 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"pipelineDescriptionList": [ {"description": "This is my first pipeline", "fields": [
        {"key": "@pipelineState", "stringValue": "SCHEDULED"}, {"key": "description", "stringValue": "This is my first
        pipeline"}, {"key": "name",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePipelines"),
            headers=[
                param[XAmzTargetDescribePipelinesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_pipelines_error_mapper,
            request_options=request_options,
        )

    async def list_pipelines(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPipelinesErrorBody]:
        """Lists the pipeline identifiers for all active pipelines that you have permission to access. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ListPipelines Content-Length: 14 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {}
        Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1
        Content-Length: 39 Date: Mon, 12 Nov 2012 17:50:53 GMT {"PipelineIdList": [ {"id": "df-08785951KAKJEXAMPLE",
        "name": "MyPipeline"}, {"id": "df-08662578ISYEXAMPLE", "name": "MySecondPipeline"} ] }

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPipelines"),
            headers=[
                param[XAmzTargetListPipelinesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_pipelines_error_mapper,
            request_options=request_options,
        )

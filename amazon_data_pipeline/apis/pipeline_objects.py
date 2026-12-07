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
from ..errors.get_pipeline_definition_error import GetPipelineDefinitionErrorBody, get_pipeline_definition_error_mapper
from ..errors.put_pipeline_definition_error import PutPipelineDefinitionErrorBody, put_pipeline_definition_error_mapper
from ..errors.validate_pipeline_definition_error import (
    ValidatePipelineDefinitionErrorBody,
    validate_pipeline_definition_error_mapper,
)
from ..models.enums.x_amz_target_aws_data_pipeline_pipeline_objects_api import (
    XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr,
)
from ..models.enums.x_amz_target_put_pipeline_definition import XAmzTargetPutPipelineDefinitionOrStr
from ..models.enums.x_amz_target_validate_pipeline_definition import XAmzTargetValidatePipelineDefinitionOrStr
from ..server.server import Server


class PipelineObjects:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PipelineObjectsWithRawResponse(client, server, auth)

    def get_pipeline_definition(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the definition of the specified pipeline. You can call GetPipelineDefinition to retrieve the pipeline
        definition that you provided using PutPipelineDefinition. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.GetPipelineDefinition Content-Length: 40 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId: e28309e5-0776-11e2-8a14-21bb8a1f50ef Content-Type:
        application/x-amz-json-1.1 Content-Length: 890 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineObjects": [
        {"fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ], "id": "Default", "name": "Default"},
        {"fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue":
        "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue":
        "2012-09-25T18:00:00"} ], "id": "Schedule", "name": "Schedule"}, {"fields": [ {"key": "schedule", "refValue":
        "Schedule"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key":
        "type", "stringValue": "ShellCommandActivity"} ], "id

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_pipeline_definition(x_amz_target, request_options=request_options))

    def put_pipeline_definition(
        self, x_amz_target: XAmzTargetPutPipelineDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds tasks, schedules, and preconditions to the specified pipeline. You can use PutPipelineDefinition to
        populate a new pipeline. PutPipelineDefinition also validates the configuration as it adds it to the pipeline.
        Changes to the pipeline are saved unless one of the following three validation errors exists in the pipeline. An
        object is missing a name or identifier field. A string or reference field is empty. The number of objects in the
        pipeline exceeds the maximum allowed objects. The pipeline is in a FINISHED state. Pipeline object definitions
        are passed to the PutPipelineDefinition action and returned by the GetPipelineDefinition action. Example 1 This
        example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PutPipelineDefinition Content-Length: 914 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0937003356ZJEXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "workerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "sta

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_pipeline_definition(x_amz_target, request_options=request_options))

    def validate_pipeline_definition(
        self,
        x_amz_target: XAmzTargetValidatePipelineDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Validates the specified pipeline definition to ensure that it is well formed and can be run without error.
        Example 1 This example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ValidatePipelineDefinition Content-Length: 936 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "MyworkerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"},
        {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] },
        {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"},
        {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule",
        "refValue": "Schedule"} ] } ] } x-amzn-RequestId: 92c9f347-0776-11e2-8a14-21bb8a1f50ef Content-Type: application

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.validate_pipeline_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PipelineObjectsWithRawResponse:
        return self._with_raw_response


class AsyncPipelineObjects:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPipelineObjectsWithRawResponse(client, server, auth)

    async def get_pipeline_definition(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the definition of the specified pipeline. You can call GetPipelineDefinition to retrieve the pipeline
        definition that you provided using PutPipelineDefinition. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.GetPipelineDefinition Content-Length: 40 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId: e28309e5-0776-11e2-8a14-21bb8a1f50ef Content-Type:
        application/x-amz-json-1.1 Content-Length: 890 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineObjects": [
        {"fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ], "id": "Default", "name": "Default"},
        {"fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue":
        "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue":
        "2012-09-25T18:00:00"} ], "id": "Schedule", "name": "Schedule"}, {"fields": [ {"key": "schedule", "refValue":
        "Schedule"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key":
        "type", "stringValue": "ShellCommandActivity"} ], "id

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_pipeline_definition(x_amz_target, request_options=request_options)
        )

    async def put_pipeline_definition(
        self,
        x_amz_target: XAmzTargetPutPipelineDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds tasks, schedules, and preconditions to the specified pipeline. You can use PutPipelineDefinition to
        populate a new pipeline. PutPipelineDefinition also validates the configuration as it adds it to the pipeline.
        Changes to the pipeline are saved unless one of the following three validation errors exists in the pipeline. An
        object is missing a name or identifier field. A string or reference field is empty. The number of objects in the
        pipeline exceeds the maximum allowed objects. The pipeline is in a FINISHED state. Pipeline object definitions
        are passed to the PutPipelineDefinition action and returned by the GetPipelineDefinition action. Example 1 This
        example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PutPipelineDefinition Content-Length: 914 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0937003356ZJEXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "workerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "sta

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_pipeline_definition(x_amz_target, request_options=request_options)
        )

    async def validate_pipeline_definition(
        self,
        x_amz_target: XAmzTargetValidatePipelineDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Validates the specified pipeline definition to ensure that it is well formed and can be run without error.
        Example 1 This example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ValidatePipelineDefinition Content-Length: 936 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "MyworkerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"},
        {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] },
        {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"},
        {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule",
        "refValue": "Schedule"} ] } ] } x-amzn-RequestId: 92c9f347-0776-11e2-8a14-21bb8a1f50ef Content-Type: application

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.validate_pipeline_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPipelineObjectsWithRawResponse:
        return self._with_raw_response


class PipelineObjectsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_pipeline_definition(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPipelineDefinitionErrorBody]:
        """Gets the definition of the specified pipeline. You can call GetPipelineDefinition to retrieve the pipeline
        definition that you provided using PutPipelineDefinition. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.GetPipelineDefinition Content-Length: 40 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId: e28309e5-0776-11e2-8a14-21bb8a1f50ef Content-Type:
        application/x-amz-json-1.1 Content-Length: 890 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineObjects": [
        {"fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ], "id": "Default", "name": "Default"},
        {"fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue":
        "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue":
        "2012-09-25T18:00:00"} ], "id": "Schedule", "name": "Schedule"}, {"fields": [ {"key": "schedule", "refValue":
        "Schedule"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key":
        "type", "stringValue": "ShellCommandActivity"} ], "id

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipelineDefinition"),
            headers=[
                param[XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_pipeline_definition_error_mapper,
            request_options=request_options,
        )

    def put_pipeline_definition(
        self, x_amz_target: XAmzTargetPutPipelineDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPipelineDefinitionErrorBody]:
        """Adds tasks, schedules, and preconditions to the specified pipeline. You can use PutPipelineDefinition to
        populate a new pipeline. PutPipelineDefinition also validates the configuration as it adds it to the pipeline.
        Changes to the pipeline are saved unless one of the following three validation errors exists in the pipeline. An
        object is missing a name or identifier field. A string or reference field is empty. The number of objects in the
        pipeline exceeds the maximum allowed objects. The pipeline is in a FINISHED state. Pipeline object definitions
        are passed to the PutPipelineDefinition action and returned by the GetPipelineDefinition action. Example 1 This
        example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PutPipelineDefinition Content-Length: 914 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0937003356ZJEXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "workerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "sta

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPipelineDefinition"),
            headers=[
                param[XAmzTargetPutPipelineDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_pipeline_definition_error_mapper,
            request_options=request_options,
        )

    def validate_pipeline_definition(
        self,
        x_amz_target: XAmzTargetValidatePipelineDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ValidatePipelineDefinitionErrorBody]:
        """Validates the specified pipeline definition to ensure that it is well formed and can be run without error.
        Example 1 This example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ValidatePipelineDefinition Content-Length: 936 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "MyworkerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"},
        {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] },
        {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"},
        {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule",
        "refValue": "Schedule"} ] } ] } x-amzn-RequestId: 92c9f347-0776-11e2-8a14-21bb8a1f50ef Content-Type: application

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ValidatePipelineDefinition"),
            headers=[
                param[XAmzTargetValidatePipelineDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=validate_pipeline_definition_error_mapper,
            request_options=request_options,
        )


class AsyncPipelineObjectsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_pipeline_definition(
        self,
        x_amz_target: XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPipelineDefinitionErrorBody]:
        """Gets the definition of the specified pipeline. You can call GetPipelineDefinition to retrieve the pipeline
        definition that you provided using PutPipelineDefinition. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.GetPipelineDefinition Content-Length: 40 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE"} x-amzn-RequestId: e28309e5-0776-11e2-8a14-21bb8a1f50ef Content-Type:
        application/x-amz-json-1.1 Content-Length: 890 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineObjects": [
        {"fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ], "id": "Default", "name": "Default"},
        {"fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue":
        "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue":
        "2012-09-25T18:00:00"} ], "id": "Schedule", "name": "Schedule"}, {"fields": [ {"key": "schedule", "refValue":
        "Schedule"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key":
        "type", "stringValue": "ShellCommandActivity"} ], "id

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipelineDefinition"),
            headers=[
                param[XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_pipeline_definition_error_mapper,
            request_options=request_options,
        )

    async def put_pipeline_definition(
        self,
        x_amz_target: XAmzTargetPutPipelineDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutPipelineDefinitionErrorBody]:
        """Adds tasks, schedules, and preconditions to the specified pipeline. You can use PutPipelineDefinition to
        populate a new pipeline. PutPipelineDefinition also validates the configuration as it adds it to the pipeline.
        Changes to the pipeline are saved unless one of the following three validation errors exists in the pipeline. An
        object is missing a name or identifier field. A string or reference field is empty. The number of objects in the
        pipeline exceeds the maximum allowed objects. The pipeline is in a FINISHED state. Pipeline object definitions
        are passed to the PutPipelineDefinition action and returned by the GetPipelineDefinition action. Example 1 This
        example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PutPipelineDefinition Content-Length: 914 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0937003356ZJEXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "workerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "sta

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPipelineDefinition"),
            headers=[
                param[XAmzTargetPutPipelineDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_pipeline_definition_error_mapper,
            request_options=request_options,
        )

    async def validate_pipeline_definition(
        self,
        x_amz_target: XAmzTargetValidatePipelineDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ValidatePipelineDefinitionErrorBody]:
        """Validates the specified pipeline definition to ensure that it is well formed and can be run without error.
        Example 1 This example sets an valid pipeline configuration and returns success. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ValidatePipelineDefinition Content-Length: 936 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [
        {"key": "workerGroup", "stringValue": "MyworkerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [
        {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"},
        {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] },
        {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"},
        {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule",
        "refValue": "Schedule"} ] } ] } x-amzn-RequestId: 92c9f347-0776-11e2-8a14-21bb8a1f50ef Content-Type: application

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ValidatePipelineDefinition"),
            headers=[
                param[XAmzTargetValidatePipelineDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=validate_pipeline_definition_error_mapper,
            request_options=request_options,
        )

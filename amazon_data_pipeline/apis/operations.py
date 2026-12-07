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
from ..errors.activate_pipeline_error import ActivatePipelineErrorBody, activate_pipeline_error_mapper
from ..errors.deactivate_pipeline_error import DeactivatePipelineErrorBody, deactivate_pipeline_error_mapper
from ..errors.evaluate_expression_error import EvaluateExpressionErrorBody, evaluate_expression_error_mapper
from ..errors.poll_for_task_error import PollForTaskErrorBody, poll_for_task_error_mapper
from ..errors.query_objects_error import QueryObjectsErrorBody, query_objects_error_mapper
from ..errors.report_task_progress_error import ReportTaskProgressErrorBody, report_task_progress_error_mapper
from ..errors.report_task_runner_heartbeat_error import (
    ReportTaskRunnerHeartbeatErrorBody,
    report_task_runner_heartbeat_error_mapper,
)
from ..errors.set_status_error import SetStatusErrorBody, set_status_error_mapper
from ..errors.set_task_status_error import SetTaskStatusErrorBody, set_task_status_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_deactivate_pipeline import XAmzTargetDeactivatePipelineOrStr
from ..models.enums.x_amz_target_evaluate_expression import XAmzTargetEvaluateExpressionOrStr
from ..models.enums.x_amz_target_poll_for_task import XAmzTargetPollForTaskOrStr
from ..models.enums.x_amz_target_query_objects import XAmzTargetQueryObjectsOrStr
from ..models.enums.x_amz_target_report_task_progress import XAmzTargetReportTaskProgressOrStr
from ..models.enums.x_amz_target_report_task_runner_heartbeat import XAmzTargetReportTaskRunnerHeartbeatOrStr
from ..models.enums.x_amz_target_set_status import XAmzTargetSetStatusOrStr
from ..models.enums.x_amz_target_set_task_status import XAmzTargetSetTaskStatusOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def activate_pipeline(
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
        return unwrap(self._with_raw_response.activate_pipeline(x_amz_target, request_options=request_options))

    def deactivate_pipeline(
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
        return unwrap(self._with_raw_response.deactivate_pipeline(x_amz_target, request_options=request_options))

    def evaluate_expression(
        self, x_amz_target: XAmzTargetEvaluateExpressionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Task runners call EvaluateExpression to evaluate a string in the context of the specified object. For
        example, a task runner can evaluate SQL queries stored in Amazon S3. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 164 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-08785951KAKJEXAMPLE", "objectId": "Schedule", "expression": "Transform started at
        #{startDateTime} and finished at #{endDateTime}"} x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9
        Content-Type: application/x-amz-json-1.1 Content-Length: 103 Date: Mon, 12 Nov 2012 17:50:53 GMT
        {"evaluatedExpression": "Transform started at 2012-12-12T00:00:00 and finished at 2012-12-21T18:00:00"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException;
                TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.evaluate_expression(x_amz_target, request_options=request_options))

    def poll_for_task(
        self, x_amz_target: XAmzTargetPollForTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Task runners call PollForTask to receive a task to perform from AWS Data Pipeline. The task runner specifies
        which tasks it can perform by setting a value for the workerGroup parameter. The task returned can come from any
        of the pipelines that match the workerGroup value passed in by the task runner and that was launched using the
        IAM user credentials specified by the task runner. If tasks are ready in the work queue, PollForTask returns a
        response immediately. If no tasks are available in the queue, PollForTask uses long-polling and holds on to a
        poll connection for up to a 90 seconds, during which time the first newly scheduled task is handed to the task
        runner. To accomodate this, set the socket timeout in your task runner to 90 seconds. The task runner should not
        call PollForTask again on the same workerGroup until it receives a response, and this can take up to 90 seconds.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PollForTask Content-Length:
        59 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization:
        AuthParams {"workerGroup": "MyworkerGroup", "hostname": "example.com"} x-amzn-RequestId: 41c71

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.poll_for_task(x_amz_target, request_options=request_options))

    def query_objects(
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
        return unwrap(self._with_raw_response.query_objects(x_amz_target, request_options=request_options))

    def report_task_progress(
        self, x_amz_target: XAmzTargetReportTaskProgressOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Task runners call ReportTaskProgress when assigned a task to acknowledge that it has the task. If the web
        service does not receive this acknowledgement within 2 minutes, it assigns the task in a subsequent PollForTask
        call. After this initial acknowledgement, the task runner only needs to report progress every 15 minutes to
        maintain its ownership of the task. You can change this reporting time from 15 minutes by specifying a
        reportProgressTimeout field in your pipeline. If a task runner does not report its status after 5 minutes, AWS
        Data Pipeline assumes that the task runner is unable to process the task and reassigns the task in a subsequent
        response to PollForTask. Task runners should call ReportTaskProgress every 60 seconds. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskProgress Content-Length: 832 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUee

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException;
                TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.report_task_progress(x_amz_target, request_options=request_options))

    def report_task_runner_heartbeat(
        self,
        x_amz_target: XAmzTargetReportTaskRunnerHeartbeatOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Task runners call ReportTaskRunnerHeartbeat every 15 minutes to indicate that they are operational. If the
        AWS Data Pipeline Task Runner is launched on a resource managed by AWS Data Pipeline, the web service can use
        this call to detect when the task runner application has failed and restart a new instance. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskRunnerHeartbeat Content-Length: 84
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskrunnerId": "1234567890", "workerGroup": "wg-12345", "hostname": "example.com"} Status: x-amzn-RequestId:
        b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 20 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"terminate": false}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.report_task_runner_heartbeat(x_amz_target, request_options=request_options)
        )

    def set_status(
        self, x_amz_target: XAmzTargetSetStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Requests that the status of the specified physical or logical pipeline objects be updated in the specified
        pipeline. This update might not occur immediately, but is eventually consistent. The status that can be set
        depends on the type of object (for example, DataNode or Activity). You cannot perform this operation on FINISHED
        pipelines and attempting to do so returns InvalidRequestException. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetStatus Content-Length: 100 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0634701J7KEXAMPLE", "objectIds": ["o-08600941GHJWMBR9E2"], "status": "pause"}
        x-amzn-RequestId: e83b8ab7-076a-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_status(x_amz_target, request_options=request_options))

    def set_task_status(
        self, x_amz_target: XAmzTargetSetTaskStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Task runners call SetTaskStatus to notify AWS Data Pipeline that a task is completed and provide information
        about the final status. A task runner makes this call regardless of whether the task was sucessful. A task
        runner does not need to call SetTaskStatus for tasks that are canceled by the web service during a call to
        ReportTaskProgress. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.SetTaskStatus Content-Length: 847 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUeepwUOFOuRLS6JVtZoYwpF56E+Yfk1IcGpFOvCZ01B4Bkuu7x3J+MD/j6kJgZLAgbCJQtI3eiW3kdGmX0p0I2BdY1ZsX6b4UiSvM3OMj6NEHJCJL4E0ZfitnhCoe24Kvjo6C2hFbZq+ei/HPgSXBQMSagkr4vS9c0ChzxH2+LNYvec6bY4kymkaZI1dvOzmpa0FcnGf5AjSK4GpsViZ/ujz6zxFv81qBXzjF0/4M1775rjV1VUdyKaixiA/sJiACNezqZqETidp8d24BDPRhGsj6pBCrnelqGFrk/gXEXUsJ+xwMifRC8UVwiKekpAvHUywVk7Ku4jH/n3i2VoLRP6FXwpUbelu34iiZ9czpXyLtyPKwxa87dlrnRVURwkcVjOt2Mcrcaqe+cbWHvNR

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException;
                TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_task_status(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def activate_pipeline(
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
        return unwrap(await self._with_raw_response.activate_pipeline(x_amz_target, request_options=request_options))

    async def deactivate_pipeline(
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
        return unwrap(await self._with_raw_response.deactivate_pipeline(x_amz_target, request_options=request_options))

    async def evaluate_expression(
        self,
        x_amz_target: XAmzTargetEvaluateExpressionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Task runners call EvaluateExpression to evaluate a string in the context of the specified object. For
        example, a task runner can evaluate SQL queries stored in Amazon S3. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 164 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-08785951KAKJEXAMPLE", "objectId": "Schedule", "expression": "Transform started at
        #{startDateTime} and finished at #{endDateTime}"} x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9
        Content-Type: application/x-amz-json-1.1 Content-Length: 103 Date: Mon, 12 Nov 2012 17:50:53 GMT
        {"evaluatedExpression": "Transform started at 2012-12-12T00:00:00 and finished at 2012-12-21T18:00:00"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException;
                TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.evaluate_expression(x_amz_target, request_options=request_options))

    async def poll_for_task(
        self, x_amz_target: XAmzTargetPollForTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Task runners call PollForTask to receive a task to perform from AWS Data Pipeline. The task runner specifies
        which tasks it can perform by setting a value for the workerGroup parameter. The task returned can come from any
        of the pipelines that match the workerGroup value passed in by the task runner and that was launched using the
        IAM user credentials specified by the task runner. If tasks are ready in the work queue, PollForTask returns a
        response immediately. If no tasks are available in the queue, PollForTask uses long-polling and holds on to a
        poll connection for up to a 90 seconds, during which time the first newly scheduled task is handed to the task
        runner. To accomodate this, set the socket timeout in your task runner to 90 seconds. The task runner should not
        call PollForTask again on the same workerGroup until it receives a response, and this can take up to 90 seconds.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PollForTask Content-Length:
        59 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization:
        AuthParams {"workerGroup": "MyworkerGroup", "hostname": "example.com"} x-amzn-RequestId: 41c71

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.poll_for_task(x_amz_target, request_options=request_options))

    async def query_objects(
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
        return unwrap(await self._with_raw_response.query_objects(x_amz_target, request_options=request_options))

    async def report_task_progress(
        self,
        x_amz_target: XAmzTargetReportTaskProgressOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Task runners call ReportTaskProgress when assigned a task to acknowledge that it has the task. If the web
        service does not receive this acknowledgement within 2 minutes, it assigns the task in a subsequent PollForTask
        call. After this initial acknowledgement, the task runner only needs to report progress every 15 minutes to
        maintain its ownership of the task. You can change this reporting time from 15 minutes by specifying a
        reportProgressTimeout field in your pipeline. If a task runner does not report its status after 5 minutes, AWS
        Data Pipeline assumes that the task runner is unable to process the task and reassigns the task in a subsequent
        response to PollForTask. Task runners should call ReportTaskProgress every 60 seconds. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskProgress Content-Length: 832 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUee

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException;
                TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.report_task_progress(x_amz_target, request_options=request_options))

    async def report_task_runner_heartbeat(
        self,
        x_amz_target: XAmzTargetReportTaskRunnerHeartbeatOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Task runners call ReportTaskRunnerHeartbeat every 15 minutes to indicate that they are operational. If the
        AWS Data Pipeline Task Runner is launched on a resource managed by AWS Data Pipeline, the web service can use
        this call to detect when the task runner application has failed and restart a new instance. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskRunnerHeartbeat Content-Length: 84
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskrunnerId": "1234567890", "workerGroup": "wg-12345", "hostname": "example.com"} Status: x-amzn-RequestId:
        b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 20 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"terminate": false}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.report_task_runner_heartbeat(x_amz_target, request_options=request_options)
        )

    async def set_status(
        self, x_amz_target: XAmzTargetSetStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Requests that the status of the specified physical or logical pipeline objects be updated in the specified
        pipeline. This update might not occur immediately, but is eventually consistent. The status that can be set
        depends on the type of object (for example, DataNode or Activity). You cannot perform this operation on FINISHED
        pipelines and attempting to do so returns InvalidRequestException. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetStatus Content-Length: 100 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0634701J7KEXAMPLE", "objectIds": ["o-08600941GHJWMBR9E2"], "status": "pause"}
        x-amzn-RequestId: e83b8ab7-076a-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_status(x_amz_target, request_options=request_options))

    async def set_task_status(
        self, x_amz_target: XAmzTargetSetTaskStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Task runners call SetTaskStatus to notify AWS Data Pipeline that a task is completed and provide information
        about the final status. A task runner makes this call regardless of whether the task was sucessful. A task
        runner does not need to call SetTaskStatus for tasks that are canceled by the web service during a call to
        ReportTaskProgress. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.SetTaskStatus Content-Length: 847 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUeepwUOFOuRLS6JVtZoYwpF56E+Yfk1IcGpFOvCZ01B4Bkuu7x3J+MD/j6kJgZLAgbCJQtI3eiW3kdGmX0p0I2BdY1ZsX6b4UiSvM3OMj6NEHJCJL4E0ZfitnhCoe24Kvjo6C2hFbZq+ei/HPgSXBQMSagkr4vS9c0ChzxH2+LNYvec6bY4kymkaZI1dvOzmpa0FcnGf5AjSK4GpsViZ/ujz6zxFv81qBXzjF0/4M1775rjV1VUdyKaixiA/sJiACNezqZqETidp8d24BDPRhGsj6pBCrnelqGFrk/gXEXUsJ+xwMifRC8UVwiKekpAvHUywVk7Ku4jH/n3i2VoLRP6FXwpUbelu34iiZ9czpXyLtyPKwxa87dlrnRVURwkcVjOt2Mcrcaqe+cbWHvNR

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceError InvalidRequestException; PipelineDeletedException; PipelineNotFoundException;
                TaskNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_task_status(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def activate_pipeline(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ActivatePipelineErrorBody]:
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
            error_mapper=activate_pipeline_error_mapper,
            request_options=request_options,
        )

    def deactivate_pipeline(
        self, x_amz_target: XAmzTargetDeactivatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeactivatePipelineErrorBody]:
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
            error_mapper=deactivate_pipeline_error_mapper,
            request_options=request_options,
        )

    def evaluate_expression(
        self, x_amz_target: XAmzTargetEvaluateExpressionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EvaluateExpressionErrorBody]:
        """Task runners call EvaluateExpression to evaluate a string in the context of the specified object. For
        example, a task runner can evaluate SQL queries stored in Amazon S3. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 164 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-08785951KAKJEXAMPLE", "objectId": "Schedule", "expression": "Transform started at
        #{startDateTime} and finished at #{endDateTime}"} x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9
        Content-Type: application/x-amz-json-1.1 Content-Length: 103 Date: Mon, 12 Nov 2012 17:50:53 GMT
        {"evaluatedExpression": "Transform started at 2012-12-12T00:00:00 and finished at 2012-12-21T18:00:00"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EvaluateExpression"),
            headers=[
                param[XAmzTargetEvaluateExpressionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=evaluate_expression_error_mapper,
            request_options=request_options,
        )

    def poll_for_task(
        self, x_amz_target: XAmzTargetPollForTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForTaskErrorBody]:
        """Task runners call PollForTask to receive a task to perform from AWS Data Pipeline. The task runner specifies
        which tasks it can perform by setting a value for the workerGroup parameter. The task returned can come from any
        of the pipelines that match the workerGroup value passed in by the task runner and that was launched using the
        IAM user credentials specified by the task runner. If tasks are ready in the work queue, PollForTask returns a
        response immediately. If no tasks are available in the queue, PollForTask uses long-polling and holds on to a
        poll connection for up to a 90 seconds, during which time the first newly scheduled task is handed to the task
        runner. To accomodate this, set the socket timeout in your task runner to 90 seconds. The task runner should not
        call PollForTask again on the same workerGroup until it receives a response, and this can take up to 90 seconds.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PollForTask Content-Length:
        59 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization:
        AuthParams {"workerGroup": "MyworkerGroup", "hostname": "example.com"} x-amzn-RequestId: 41c71

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PollForTask"),
            headers=[
                param[XAmzTargetPollForTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=poll_for_task_error_mapper,
            request_options=request_options,
        )

    def query_objects(
        self, x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryObjectsErrorBody]:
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
            error_mapper=query_objects_error_mapper,
            request_options=request_options,
        )

    def report_task_progress(
        self, x_amz_target: XAmzTargetReportTaskProgressOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReportTaskProgressErrorBody]:
        """Task runners call ReportTaskProgress when assigned a task to acknowledge that it has the task. If the web
        service does not receive this acknowledgement within 2 minutes, it assigns the task in a subsequent PollForTask
        call. After this initial acknowledgement, the task runner only needs to report progress every 15 minutes to
        maintain its ownership of the task. You can change this reporting time from 15 minutes by specifying a
        reportProgressTimeout field in your pipeline. If a task runner does not report its status after 5 minutes, AWS
        Data Pipeline assumes that the task runner is unable to process the task and reassigns the task in a subsequent
        response to PollForTask. Task runners should call ReportTaskProgress every 60 seconds. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskProgress Content-Length: 832 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUee

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReportTaskProgress"),
            headers=[
                param[XAmzTargetReportTaskProgressOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=report_task_progress_error_mapper,
            request_options=request_options,
        )

    def report_task_runner_heartbeat(
        self,
        x_amz_target: XAmzTargetReportTaskRunnerHeartbeatOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ReportTaskRunnerHeartbeatErrorBody]:
        """Task runners call ReportTaskRunnerHeartbeat every 15 minutes to indicate that they are operational. If the
        AWS Data Pipeline Task Runner is launched on a resource managed by AWS Data Pipeline, the web service can use
        this call to detect when the task runner application has failed and restart a new instance. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskRunnerHeartbeat Content-Length: 84
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskrunnerId": "1234567890", "workerGroup": "wg-12345", "hostname": "example.com"} Status: x-amzn-RequestId:
        b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 20 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"terminate": false}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReportTaskRunnerHeartbeat"),
            headers=[
                param[XAmzTargetReportTaskRunnerHeartbeatOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=report_task_runner_heartbeat_error_mapper,
            request_options=request_options,
        )

    def set_status(
        self, x_amz_target: XAmzTargetSetStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetStatusErrorBody]:
        """Requests that the status of the specified physical or logical pipeline objects be updated in the specified
        pipeline. This update might not occur immediately, but is eventually consistent. The status that can be set
        depends on the type of object (for example, DataNode or Activity). You cannot perform this operation on FINISHED
        pipelines and attempting to do so returns InvalidRequestException. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetStatus Content-Length: 100 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0634701J7KEXAMPLE", "objectIds": ["o-08600941GHJWMBR9E2"], "status": "pause"}
        x-amzn-RequestId: e83b8ab7-076a-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetStatus"),
            headers=[
                param[XAmzTargetSetStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_status_error_mapper,
            request_options=request_options,
        )

    def set_task_status(
        self, x_amz_target: XAmzTargetSetTaskStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetTaskStatusErrorBody]:
        """Task runners call SetTaskStatus to notify AWS Data Pipeline that a task is completed and provide information
        about the final status. A task runner makes this call regardless of whether the task was sucessful. A task
        runner does not need to call SetTaskStatus for tasks that are canceled by the web service during a call to
        ReportTaskProgress. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.SetTaskStatus Content-Length: 847 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUeepwUOFOuRLS6JVtZoYwpF56E+Yfk1IcGpFOvCZ01B4Bkuu7x3J+MD/j6kJgZLAgbCJQtI3eiW3kdGmX0p0I2BdY1ZsX6b4UiSvM3OMj6NEHJCJL4E0ZfitnhCoe24Kvjo6C2hFbZq+ei/HPgSXBQMSagkr4vS9c0ChzxH2+LNYvec6bY4kymkaZI1dvOzmpa0FcnGf5AjSK4GpsViZ/ujz6zxFv81qBXzjF0/4M1775rjV1VUdyKaixiA/sJiACNezqZqETidp8d24BDPRhGsj6pBCrnelqGFrk/gXEXUsJ+xwMifRC8UVwiKekpAvHUywVk7Ku4jH/n3i2VoLRP6FXwpUbelu34iiZ9czpXyLtyPKwxa87dlrnRVURwkcVjOt2Mcrcaqe+cbWHvNR

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetTaskStatus"),
            headers=[
                param[XAmzTargetSetTaskStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_task_status_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def activate_pipeline(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ActivatePipelineErrorBody]:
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
            error_mapper=activate_pipeline_error_mapper,
            request_options=request_options,
        )

    async def deactivate_pipeline(
        self,
        x_amz_target: XAmzTargetDeactivatePipelineOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivatePipelineErrorBody]:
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
            error_mapper=deactivate_pipeline_error_mapper,
            request_options=request_options,
        )

    async def evaluate_expression(
        self,
        x_amz_target: XAmzTargetEvaluateExpressionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EvaluateExpressionErrorBody]:
        """Task runners call EvaluateExpression to evaluate a string in the context of the specified object. For
        example, a task runner can evaluate SQL queries stored in Amazon S3. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 164 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-08785951KAKJEXAMPLE", "objectId": "Schedule", "expression": "Transform started at
        #{startDateTime} and finished at #{endDateTime}"} x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9
        Content-Type: application/x-amz-json-1.1 Content-Length: 103 Date: Mon, 12 Nov 2012 17:50:53 GMT
        {"evaluatedExpression": "Transform started at 2012-12-12T00:00:00 and finished at 2012-12-21T18:00:00"}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EvaluateExpression"),
            headers=[
                param[XAmzTargetEvaluateExpressionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=evaluate_expression_error_mapper,
            request_options=request_options,
        )

    async def poll_for_task(
        self, x_amz_target: XAmzTargetPollForTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForTaskErrorBody]:
        """Task runners call PollForTask to receive a task to perform from AWS Data Pipeline. The task runner specifies
        which tasks it can perform by setting a value for the workerGroup parameter. The task returned can come from any
        of the pipelines that match the workerGroup value passed in by the task runner and that was launched using the
        IAM user credentials specified by the task runner. If tasks are ready in the work queue, PollForTask returns a
        response immediately. If no tasks are available in the queue, PollForTask uses long-polling and holds on to a
        poll connection for up to a 90 seconds, during which time the first newly scheduled task is handed to the task
        runner. To accomodate this, set the socket timeout in your task runner to 90 seconds. The task runner should not
        call PollForTask again on the same workerGroup until it receives a response, and this can take up to 90 seconds.
        POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PollForTask Content-Length:
        59 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization:
        AuthParams {"workerGroup": "MyworkerGroup", "hostname": "example.com"} x-amzn-RequestId: 41c71

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PollForTask"),
            headers=[
                param[XAmzTargetPollForTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=poll_for_task_error_mapper,
            request_options=request_options,
        )

    async def query_objects(
        self, x_amz_target: XAmzTargetQueryObjectsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryObjectsErrorBody]:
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
            error_mapper=query_objects_error_mapper,
            request_options=request_options,
        )

    async def report_task_progress(
        self,
        x_amz_target: XAmzTargetReportTaskProgressOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ReportTaskProgressErrorBody]:
        """Task runners call ReportTaskProgress when assigned a task to acknowledge that it has the task. If the web
        service does not receive this acknowledgement within 2 minutes, it assigns the task in a subsequent PollForTask
        call. After this initial acknowledgement, the task runner only needs to report progress every 15 minutes to
        maintain its ownership of the task. You can change this reporting time from 15 minutes by specifying a
        reportProgressTimeout field in your pipeline. If a task runner does not report its status after 5 minutes, AWS
        Data Pipeline assumes that the task runner is unable to process the task and reassigns the task in a subsequent
        response to PollForTask. Task runners should call ReportTaskProgress every 60 seconds. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskProgress Content-Length: 832 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUee

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReportTaskProgress"),
            headers=[
                param[XAmzTargetReportTaskProgressOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=report_task_progress_error_mapper,
            request_options=request_options,
        )

    async def report_task_runner_heartbeat(
        self,
        x_amz_target: XAmzTargetReportTaskRunnerHeartbeatOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ReportTaskRunnerHeartbeatErrorBody]:
        """Task runners call ReportTaskRunnerHeartbeat every 15 minutes to indicate that they are operational. If the
        AWS Data Pipeline Task Runner is launched on a resource managed by AWS Data Pipeline, the web service can use
        this call to detect when the task runner application has failed and restart a new instance. POST / HTTP/1.1
        Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskRunnerHeartbeat Content-Length: 84
        Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"taskrunnerId": "1234567890", "workerGroup": "wg-12345", "hostname": "example.com"} Status: x-amzn-RequestId:
        b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 20 Date: Mon, 12
        Nov 2012 17:50:53 GMT {"terminate": false}

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReportTaskRunnerHeartbeat"),
            headers=[
                param[XAmzTargetReportTaskRunnerHeartbeatOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=report_task_runner_heartbeat_error_mapper,
            request_options=request_options,
        )

    async def set_status(
        self, x_amz_target: XAmzTargetSetStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetStatusErrorBody]:
        """Requests that the status of the specified physical or logical pipeline objects be updated in the specified
        pipeline. This update might not occur immediately, but is eventually consistent. The status that can be set
        depends on the type of object (for example, DataNode or Activity). You cannot perform this operation on FINISHED
        pipelines and attempting to do so returns InvalidRequestException. POST / HTTP/1.1 Content-Type:
        application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetStatus Content-Length: 100 Host:
        datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams
        {"pipelineId": "df-0634701J7KEXAMPLE", "objectIds": ["o-08600941GHJWMBR9E2"], "status": "pause"}
        x-amzn-RequestId: e83b8ab7-076a-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length:
        0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetStatus"),
            headers=[
                param[XAmzTargetSetStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_status_error_mapper,
            request_options=request_options,
        )

    async def set_task_status(
        self, x_amz_target: XAmzTargetSetTaskStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetTaskStatusErrorBody]:
        """Task runners call SetTaskStatus to notify AWS Data Pipeline that a task is completed and provide information
        about the final status. A task runner makes this call regardless of whether the task was sucessful. A task
        runner does not need to call SetTaskStatus for tasks that are canceled by the web service during a call to
        ReportTaskProgress. POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target:
        DataPipeline.SetTaskStatus Content-Length: 847 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12
        Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId":
        "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUeepwUOFOuRLS6JVtZoYwpF56E+Yfk1IcGpFOvCZ01B4Bkuu7x3J+MD/j6kJgZLAgbCJQtI3eiW3kdGmX0p0I2BdY1ZsX6b4UiSvM3OMj6NEHJCJL4E0ZfitnhCoe24Kvjo6C2hFbZq+ei/HPgSXBQMSagkr4vS9c0ChzxH2+LNYvec6bY4kymkaZI1dvOzmpa0FcnGf5AjSK4GpsViZ/ujz6zxFv81qBXzjF0/4M1775rjV1VUdyKaixiA/sJiACNezqZqETidp8d24BDPRhGsj6pBCrnelqGFrk/gXEXUsJ+xwMifRC8UVwiKekpAvHUywVk7Ku4jH/n3i2VoLRP6FXwpUbelu34iiZ9czpXyLtyPKwxa87dlrnRVURwkcVjOt2Mcrcaqe+cbWHvNR

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetTaskStatus"),
            headers=[
                param[XAmzTargetSetTaskStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_task_status_error_mapper,
            request_options=request_options,
        )

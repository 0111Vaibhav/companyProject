FROM public.ecr.aws/lambda/python:3.10

RUN yum install -y mesa-libGL && yum clean all

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . ${LAMBDA_TASK_ROOT}

CMD ["app.handler"]

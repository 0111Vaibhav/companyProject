# 🧠 CV Image Processing Pipeline (AWS Serverless)

A serverless computer vision pipeline built using **AWS CDK**, **AWS Lambda (Docker-based)**, **Amazon S3**, and **OpenCV**.  
Images uploaded to S3 are automatically processed using OpenCV and the results are stored back in S3.

This project demonstrates **real-world AWS architecture**, avoids common CDK pitfalls (cyclic dependencies, Lambda size limits), and remains **AWS Free Tier safe**.

---

## 📌 Key Features

- Event-driven architecture using **S3 → Lambda**
- **Docker-based Lambda** (no Lambda layers, no size limits)
- OpenCV bundled inside Docker image
- Single CDK stack (no cyclic dependencies)
- Free-tier friendly design
- Production-style project structure

---

## 🏗️ Architecture Overview

```
User
  |
  | Upload image
  v
Amazon S3 (uploads/)
  |
  | S3 Event Notification
  v
AWS Lambda (Docker Image + OpenCV)
  |
  | Process image
  v
Amazon S3 (outputs/)
```

---

## 🧰 Technologies Used

- **AWS CDK v2** – Infrastructure as Code
- **AWS Lambda (Docker Image)** – Compute
- **Amazon S3** – Storage & event trigger
- **Amazon ECR** – Docker image registry
- **Docker**
- **Python 3.10**
- **OpenCV (opencv-python-headless)**

---

## 📂 Final Project Structure

```
companyProject/
│
├── infra/                          # AWS CDK Infrastructure
│   ├── bin/
│   │   └── app.ts
│   ├── lib/
│   │   └── cv-pipeline-stack.ts
│   ├── package.json
│   ├── tsconfig.json
│   └── cdk.json
│
├── lambda/                         # Lambda Docker Image
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── requirements.txt
│   ├── app.py
│   ├── src/
│   │   └── pipeline.py
│   └── haarcascades/
│       └── haarcascade_frontalface_default.xml
│
├── .gitignore
└── README.md
```

---

## ⚙️ How the Pipeline Works

1. An image is uploaded to:
   ```
   uploads/<image-name>.jpg
   ```

2. Amazon S3 triggers the Lambda function automatically.

3. Lambda:
   - Downloads the image to `/tmp`
   - Processes it using OpenCV
   - Generates the output image

4. The processed image is uploaded to:
   ```
   outputs/<image-name>.jpg
   ```

---

## 🐳 Docker & OpenCV Setup

### Dockerfile

```dockerfile
FROM public.ecr.aws/lambda/python:3.10

RUN yum install -y mesa-libGL && yum clean all

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . ${LAMBDA_TASK_ROOT}

CMD ["app.handler"]
```

### Python Dependencies

```
opencv-python-headless
numpy
boto3
```

OpenCV is **inside the Docker image**, not in Lambda layers.

---

## 🚀 Deployment Instructions

### Prerequisites

- AWS CLI configured
- Docker running
- Node.js installed
- AWS CDK installed

### Deploy

```bash
cd infra
cdk deploy
```

You should see:
```
Building Docker image...
Publishing asset...
```

---

## 🧪 Testing the Pipeline

1. Upload an image to S3:
   ```
   uploads/test.jpg
   ```

2. Check the output in:
   ```
   outputs/test.jpg
   ```

3. View logs:
   ```
   CloudWatch → /aws/lambda/CvImageLambda
   ```

---

## 💰 AWS Free Tier Considerations

This project stays within AWS Free Tier limits:

- **ECR**: Docker image size ≈ 314 MB (< 500 MB free tier)
- **Lambda**: Very low invocation count
- **S3**: Minimal storage usage
- **No API Gateway** (reduces cost)

---

## 🧠 Key Learnings

- Difference between ZIP-based and Docker-based Lambda
- Why Docker images replace Lambda layers for heavy dependencies
- How cyclic dependencies occur in CDK and how to avoid them
- Event-driven serverless design using S3
- Practical OpenCV deployment on AWS

---

## 🔮 Possible Improvements

- Add API Gateway with pre-signed upload URLs
- Add Dead Letter Queue (DLQ)
- Add CloudWatch alarms
- CI/CD pipeline (GitHub Actions)
- Multiple image processing pipelines

---

## 👤 Author

**Vaibhav Pithaya**  
IT Engineering Student  
AWS CDK • Serverless • Computer Vision

---

## ✅ Status

✔ Working  
✔ Free-tier safe  
✔ Production-style  
✔ Fully documented

import { Stack, StackProps, Duration, RemovalPolicy } from "aws-cdk-lib";
import { Construct } from "constructs";
import * as s3 from "aws-cdk-lib/aws-s3";
import * as s3n from "aws-cdk-lib/aws-s3-notifications";
import * as lambda from "aws-cdk-lib/aws-lambda";

export class CvPipelineStack extends Stack {
  constructor(scope: Construct, id: string, props?: StackProps) {
    super(scope, id, props);

    // ---------------- S3 BUCKET ----------------
    const bucket = new s3.Bucket(this, "CvImageBucket", {
      bucketName: `cv-image-processing-${this.account}-${this.region}`,
      removalPolicy: RemovalPolicy.DESTROY,
      autoDeleteObjects: true,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
    });

    // ------------- LAMBDA (DOCKER IMAGE) -------------
    const cvLambda = new lambda.DockerImageFunction(this, "CvImageLambda", {
      code: lambda.DockerImageCode.fromImageAsset("../lambda"),
      timeout: Duration.seconds(60),
      memorySize: 2048,
      environment: {
        BUCKET_NAME: bucket.bucketName,
      },
    });

    // ---------- S3 PERMISSIONS ----------
    bucket.grantReadWrite(cvLambda);

    // -------- S3 → LAMBDA TRIGGER --------
    bucket.addEventNotification(
      s3.EventType.OBJECT_CREATED,
      new s3n.LambdaDestination(cvLambda),
      { prefix: "uploads/" }
    );
  }
}

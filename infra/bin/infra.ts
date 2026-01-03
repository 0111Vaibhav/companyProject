import * as cdk from "aws-cdk-lib";
import { CvPipelineStack } from "../lib/cv-pipeline-stack";

const app = new cdk.App();

new CvPipelineStack(app, "CvPipelineStack");

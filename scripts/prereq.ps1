# PowerShell version of prereq.sh

param(
    [string]$BucketName = "customersupport",
    [string]$InfraStackName = "CustomerSupportStackInfra",
    [string]$CognitoStackName = "CustomerSupportStackCognito"
)

$InfraTemplateFile = "prerequisite/infrastructure.yaml"
$CognitoTemplateFile = "prerequisite/cognito.yaml"
$Region = (aws configure get region)
$AccountId = (aws sts get-caller-identity --query Account --output text)
$FullBucketName = "$BucketName-$AccountId"
$ZipFile = "lambda.zip"
$LambdaSrc = "prerequisite/lambda/python"
$S3Key = $ZipFile

Write-Host "Using S3 bucket: $FullBucketName"
if ($Region -eq "us-east-1") {
    aws s3api create-bucket --bucket $FullBucketName 2>$null
} else {
    aws s3api create-bucket --bucket $FullBucketName --region $Region --create-bucket-configuration LocationConstraint=$Region 2>$null
}

Write-Host "Zipping contents of $LambdaSrc into $ZipFile..."
Compress-Archive -Path "$LambdaSrc\*" -DestinationPath $ZipFile -Force

Write-Host "Uploading $ZipFile to s3://$FullBucketName/$S3Key..."
aws s3 cp $ZipFile "s3://$FullBucketName/$S3Key"

function Deploy-Stack {
    param(
        [string]$StackName,
        [string]$TemplateFile,
        [string[]]$Params
    )
    Write-Host "Deploying CloudFormation stack: $StackName"
    if ($Params.Count -gt 0) {
        $output = aws cloudformation deploy --stack-name $StackName --template-file $TemplateFile --capabilities CAPABILITY_NAMED_IAM --region $Region $Params 2>&1
    } else {
        $output = aws cloudformation deploy --stack-name $StackName --template-file $TemplateFile --capabilities CAPABILITY_NAMED_IAM --region $Region 2>&1
    }
    Write-Host $output
    if ($LASTEXITCODE -ne 0) {
        if ($output -match "No changes to deploy") {
            Write-Host "No updates for stack $StackName, continuing..."
        } else {
            Write-Host "Error deploying stack ${StackName}:"
            Write-Host $output
            exit $LASTEXITCODE
        }
    } else {
        Write-Host "Stack $StackName deployed successfully."
    }
}

Write-Host "Starting deployment of infrastructure stack..."
Deploy-Stack $InfraStackName $InfraTemplateFile @()

Write-Host "Starting deployment of Cognito stack..."
Deploy-Stack $CognitoStackName $CognitoTemplateFile @()

Write-Host "Fetching Knowledge Base and Data Source IDs from SSM..."

python prerequisite/knowledge_base.py --mode create

Write-Host "Deployment complete."
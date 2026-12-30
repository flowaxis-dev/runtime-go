package main

import (
	"context"
	"fmt"

	"github.com/aws/aws-lambda-go/lambda"
	"github.com/aws/aws-sdk-go-v2/config"
	"github.com/aws/aws-sdk-go-v2/service/dynamodb"
	"github.com/aws/aws-sdk-go-v2/service/s3"
	"github.com/aws/aws-sdk-go-v2/service/sqs"
	"github.com/aws/aws-sdk-go-v2/service/ssm"
	"github.com/google/uuid"
	"github.com/jackc/pgx/v5"
)

func handler(ctx context.Context) (string, error) {
	c, err := config.LoadDefaultConfig(ctx)
	if err != nil {
		return "", err
	}
	_, _ = pgx.Connect(ctx, "")
	return fmt.Sprint(uuid.NewString(), dynamodb.NewFromConfig(c), s3.NewFromConfig(c), sqs.NewFromConfig(c), ssm.NewFromConfig(c)), nil
}
func id() string { return uuid.NewString() }
func main() { fmt.Println(id()); lambda.Start(handler) }

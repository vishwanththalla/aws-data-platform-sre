import boto3
import logging
from botocore.exceptions import BotoCoreError, ClientError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def main():
    try:
        session = boto3.Session(
            profile_name="sre-lab",
            region_name="us-east-1"
        )

        sts = session.client("sts")
        sts.get_caller_identity()

        logging.info("AWS authentication successful")
        logging.info("Region: %s", session.region_name)

        s3 = session.client("s3")
        buckets = s3.list_buckets()["Buckets"]

        logging.info("S3 buckets: %s", len(buckets))

        ec2 = session.client("ec2")
        instances = []

        for page in ec2.get_paginator(
            "describe_instances"
        ).paginate():
            for reservation in page["Reservations"]:
                instances.extend(reservation["Instances"])

        logging.info("EC2 instances: %s", len(instances))

        rds = session.client("rds")
        databases = []

        for page in rds.get_paginator(
            "describe_db_instances"
        ).paginate():
            databases.extend(page["DBInstances"])

        logging.info("RDS instances: %s", len(databases))

        logging.info("AWS inventory check completed")
        return 0

    except (BotoCoreError, ClientError) as error:
        logging.error("AWS check failed: %s", error)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

from prefect import serve
from prefect.client.schemas.schedules import CronSchedule

from flows.pipeline import (
    all_flow,
    train_flow,
    predict_flow,
    evaluate_flow,
    install_flow,
    clean_flow,
    code_flow,
)

TZ = "Africa/Tunis"

deployments = [
    all_flow.to_deployment(
        name="all-deployment",
        schedules=[CronSchedule(cron="0 2 * * *", timezone=TZ)],
        tags=["mlops", "full-pipeline"],
    ),
    train_flow.to_deployment(
        name="train-deployment",
        schedules=[CronSchedule(cron="0 3 * * 1", timezone=TZ)],
        tags=["mlops", "training"],
    ),
    predict_flow.to_deployment(
        name="predict-deployment",
        schedules=[CronSchedule(cron="0 * * * *", timezone=TZ)],
        tags=["mlops", "prediction"],
    ),
    evaluate_flow.to_deployment(
        name="evaluate-deployment",
        tags=["mlops", "evaluation"],
    ),
    install_flow.to_deployment(
        name="install-deployment",
        tags=["mlops", "install"],
    ),
    clean_flow.to_deployment(
        name="clean-deployment",
        tags=["mlops", "clean"],
    ),
    code_flow.to_deployment(
        name="code-deployment",
        tags=["mlops", "code"],
    ),
]

if __name__ == "__main__":
    print("Demarrage des 7 deployments Prefect...")
    serve(*deployments)

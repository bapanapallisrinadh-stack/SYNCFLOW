import time

from src.performance_monitor import monitor_performance


@monitor_performance
def sample_pipeline_task():

    time.sleep(2)

    return "Task completed successfully"


if __name__ == "__main__":

    result = sample_pipeline_task()

    print("\nResult:", result)
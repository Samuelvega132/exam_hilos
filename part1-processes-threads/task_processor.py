import multiprocessing
import random
import threading
import time


class TaskProcessor:
    def __init__(self):
        self.thread_lock = threading.Lock()

    def process_task(self, task_id, difficulty):
        """Simula procesamiento con diferente dificultad."""
        print(f"Iniciando tarea {task_id} (dificultad: {difficulty})")
        processing_time = difficulty * 0.3
        time.sleep(processing_time)
        result = task_id * difficulty
        print(f"Tarea {task_id} completada - Resultado: {result}")
        return result

    def _worker_thread(self, task_id, difficulty, completed_counter):
        self.process_task(task_id, difficulty)
        with self.thread_lock:
            completed_counter[0] += 1

    def _worker_process(self, task_id, difficulty, completed_counter):
        self.process_task(task_id, difficulty)
        with completed_counter.get_lock():
            completed_counter.value += 1

    def run_with_threads(self, tasks):
        completed_counter = [0]
        threads = []

        start_time = time.perf_counter()
        for task_id, difficulty in tasks:
            thread = threading.Thread(
                target=self._worker_thread,
                args=(task_id, difficulty, completed_counter),
            )
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        elapsed_time = time.perf_counter() - start_time
        return elapsed_time, completed_counter[0]

    def run_with_processes(self, tasks):
        completed_counter = multiprocessing.Value("i", 0)
        processes = []

        start_time = time.perf_counter()
        for task_id, difficulty in tasks:
            process = multiprocessing.Process(
                target=self._worker_process,
                args=(task_id, difficulty, completed_counter),
            )
            processes.append(process)
            process.start()

        for process in processes:
            process.join()

        elapsed_time = time.perf_counter() - start_time
        return elapsed_time, completed_counter.value


def generate_tasks(count=4):
    return [(task_id, random.randint(1, 5)) for task_id in range(1, count + 1)]


def main():
    processor = TaskProcessor()
    tasks = generate_tasks(4)

    print("Tareas generadas:")
    for task_id, difficulty in tasks:
        print(f"- Tarea {task_id}: dificultad {difficulty}")

    print("\nEjecución con hilos")
    threads_time, threads_completed = processor.run_with_threads(tasks)
    print(f"Tareas completadas con hilos: {threads_completed}")
    print(f"Tiempo total con hilos: {threads_time:.2f} segundos")

    print("\nEjecución con procesos")
    processes_time, processes_completed = processor.run_with_processes(tasks)
    print(f"Tareas completadas con procesos: {processes_completed}")
    print(f"Tiempo total con procesos: {processes_time:.2f} segundos")

    print("\nAnálisis")
    if threads_time < processes_time:
        print("Para estas tareas, los hilos fueron más rápidos porque el trabajo simulado usa espera con sleep, que es I/O-bound.")
    elif processes_time < threads_time:
        print("Para estas tareas, los procesos fueron más rápidos, aunque en este tipo de simulación no suele ser lo normal.")
    else:
        print("Ambos enfoques tuvieron un tiempo muy similar.")

    print("Regla práctica: usa hilos para tareas I/O-bound y procesos para tareas CPU-bound.")


if __name__ == "__main__":
    main()

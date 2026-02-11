from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Protocol


class ProcessingStage(Protocol):
    def process(self, data: Any) -> Any:
        pass


class ProcessingPipeline(ABC):
    def __init__(self) -> None:
        self.stages: List[ProcessingStage] = []

    @abstractmethod
    def process(self, data: Any) -> Union[str, Any]:
        pass

    def add_stage(self, stage: ProcessingStage) -> Any:
        self.stages.append(stage)


class NexusManager:
    def __init__(self) -> None:
        print("Initializing Nexus Manager...")
        print("Pipeline capacity: 1000 streams/second")
        self.piplines: List[ProcessingPipeline] = []

    def add_pipline(self, pipLine: ProcessingPipeline) -> None:
        self.piplines.append(pipLine)

    def process_data(self, data) -> None:
        for pipline in self.piplines:
            pip_name = pipline.__class__.__name__
            _format = data.get('format')
            if ((pip_name == 'JSONAdapter' and _format == 'json')
                    or (pip_name == 'CSVAdapt' and _format == 'csv')
                    or (pip_name == 'StreamAdapt' and _format == 'stream')):
                pipline.process(data.get('data'))


class JSONAdapter(ProcessingPipeline):
    def __init__(self, pipline_id) -> None:
        super().__init__()
        self.pipline_id = pipline_id

    def process(self, data: Any) -> Union[str, Any]:
        last_data = {'pipline_id': self.pipline_id, 'data': data}
        for stage in self.stages:
            try:
                last_data = stage.process(last_data)
            except ValueError as e:
                print(e)
                return
        return last_data


class CSVAdapt(ProcessingPipeline):
    def __init__(self, pipline_id) -> None:
        super().__init__()
        self.pipline_id = pipline_id

    def process(self, data: Any) -> Union[str, Any]:
        last_data = {'pipline_id': self.pipline_id, 'data': data}
        for stage in self.stages:
            try:
                last_data = stage.process(last_data)
            except ValueError as e:
                print(e)
        return last_data


class StreamAdapt(ProcessingPipeline):
    def __init__(self, pipline_id) -> None:
        super().__init__()
        self.pipline_id = pipline_id

    def process(self, data: Any) -> Union[str, Any]:
        last_data = {'pipline_id': self.pipline_id, 'data': data}
        for stage in self.stages:
            try:
                last_data = stage.process(last_data)
            except Exception as e:
                print(f"{e.__class__.__name__}: {e}")
                return None
        return last_data


class InputStage:
    def process(self, data: Any) -> Any:
        if data.get('pipline_id') == 'A':
            json_data = data.get('data')
            print(f"Input: {json_data}")
            if isinstance(json_data, Dict):
                for k in json_data.keys():
                    if not isinstance(k, str):
                        raise ValueError("Error: Json Key Should Be Str")
            else:
                raise ValueError("Error: Json Data Should Be Dict")
        elif data.get('pipline_id') == 'B':
            csv_data = data.get('data')
            print(f"Input: {csv_data}")
            if isinstance(csv_data, str):
                lines = csv_data.split('\n')
                if len(lines) >= 2:
                    header = lines[0].split(',')
                    header_count = len(header)
                    for line in lines:
                        columns_line = line.split(',')
                        if len(columns_line) == header_count:
                            continue
                        raise ValueError("Error: Csv Rows Should Be Equal")
                else:
                    raise ValueError("Error: Csv Rows Should Be 2 or More")
            else:
                raise ValueError("Error: Csv Data Are Invalid (Should Be Str)")
        elif data.get('pipline_id') == 'C':
            stream_data = data.get('data')
            # print(stream_data)
            print("Input: Real-time sensor stream")
            if isinstance(stream_data, list):
                for value in stream_data:
                    if isinstance(value, (float, int)):
                        continue
                    raise ValueError(f"The {value} Should Be Float Or Int")
            else:
                raise ValueError("The Stream Data Should Be List")
        return data


class TransformStage:
    def process(self, data: Any) -> Dict:
        if data.get('data'):
            if data.get('pipline_id') == 'A':
                print("Transform: Enriched with metadata and validation")
                json_data = data.get('data')
                if (isinstance(json_data.get('value'), float)
                        and 20 <= json_data.get('value') <= 30):
                    json_data.update({'range': 'Normal'})
                else:
                    json_data.update({'range': 'Not Normal'})
            elif data.get('pipline_id') == 'B':
                print("Transform: Parsed and structured data")
                csv_data = data.get('data')
                lines = csv_data.split('\n')
                data.update({'activity': {'logged': 0}})
                activ = data.get('activity')
                for line in lines[1:]:
                    columns = line.split(',')
                    if columns[1].lower() == 'logged':
                        activ.update({columns[1]: activ.get('logged') + 1})
            elif data.get('pipline_id') == 'C':
                print("Aggregated and filtered")
                stream_data = data.get('data')
                filtred_data = [v for v in stream_data if v > 20]
                count_filtred = len(filtred_data)
                if count_filtred > 0:
                    avg = sum(filtred_data) / count_filtred
                else:
                    avg = 0
                data.update(
                    {
                        'readings': len(filtred_data),
                        'avg': avg
                    }
                )
            return data


class OutputStage:
    def process(self, data: Any) -> Any:
        if data.get('pipline_id') == 'A':
            j_data = data.get('data')
            print("Output: Processed temperature reading: ", end="")
            print(f"{j_data.get('value')}°C ({j_data.get('range')} range)\n")
        elif data.get('pipline_id') == 'B':
            print(f"Output: User activity logged: "
                  f"{data.get('activity').get('logged')} actions processed\n")
        elif data.get('pipline_id') == 'C':
            print(f"Output: Stream summary: {data.get('readings')}"
                  f" readings, avg: {data.get('avg'):.1f}")


if __name__ == '__main__':
    print("=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n")

    manager = NexusManager()
    print("Creating Data Processing Pipeline...\n")
    print("Stage 1: Input validation and parsing")
    stage1 = InputStage()
    print("Stage 2: Data transformation and enrichment")
    stage2 = TransformStage()
    print("Stage 3: Output formatting and delivery")
    stage3 = OutputStage()
    print("\n=== Multi-Format Data Processing ===\n")
    json_data = {"sensor": "temp", "value": 23.5, "unit": 'C'}
    csv_data = "user,action,timestamp\noualid,logged,2026-02-10"
    stream_data = [20]
    print("Processing JSON data through pipeline...")
    json_adapter_pipline = JSONAdapter('A')
    csv_adapter_pipline = CSVAdapt('B')
    stream_adapter_pipline = StreamAdapt('C')

    json_adapter_pipline.add_stage(stage1)
    json_adapter_pipline.add_stage(stage2)
    json_adapter_pipline.add_stage(stage3)
    manager.add_pipline(json_adapter_pipline)
    manager.process_data({'format': 'json', 'data': json_data})
    print("Processing CSV data through same pipeline...")
    csv_adapter_pipline.add_stage(stage1)
    csv_adapter_pipline.add_stage(stage2)
    csv_adapter_pipline.add_stage(stage3)
    manager.add_pipline(csv_adapter_pipline)
    manager.process_data({'format': 'csv', 'data': csv_data})
    print("Processing Stream data through same pipeline...")
    stream_adapter_pipline.add_stage(stage1)
    stream_adapter_pipline.add_stage(stage2)
    stream_adapter_pipline.add_stage(stage3)
    manager.add_pipline(stream_adapter_pipline)
    manager.process_data({'format': 'stream', 'data': stream_data})

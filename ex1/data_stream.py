from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataStream(ABC):
    def __init__(self, stream_id: str) -> None:
        self.stream_id = stream_id
        self._stats = {}

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        return data_batch

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return self._stats


class SensorStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        print("Initializing Sensor Stream...")
        print(f"Stream ID: {stream_id}, Type: Environmental Data")
        super().__init__(stream_id)

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == "high":
            return [
                d for d in data_batch if d.get('temp') > 100
                or d.get("humidity") > 70
                or d.get("pressure") > 2000
            ]
        return data_batch

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list):
            raise ValueError("Data is Invalid")
        keys = ['temp', 'humidity', 'pressure']
        if len(data_batch) != 3:
            raise ValueError("Enter Exactly Three Elements.")
        for d in data_batch:
            if (isinstance(d, dict) and len(d.keys()) == 1):
                key = list(d.keys())[0]
                if isinstance(key, str) and key.lower() in keys:
                    if key.lower() == 'temp':
                        self._stats.update({
                            'avg_temp': d.get(key),
                            'readings': len(data_batch)
                        })
                        if d.get(key) > 100:
                            print("Extreme Value For Temp is [100]")
                else:
                    raise ValueError("Data is Invalid")
                if isinstance(d.get(key), (int, float)):
                    continue
            else:
                raise ValueError("Data is Invalid")
        return f"Sensor analysis: {self._stats['readings']} readings processed"

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return self._stats


class TransactionStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        print("Initializing Transaction Stream...")
        print(f"Stream ID: {stream_id}, Type: Financial Data")
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list):
            raise ValueError("Data is Invalid")
        keys = ['buy', 'sell']
        operations = 0
        for d in data_batch:
            if (isinstance(d, dict) and len(d.keys()) == 1):
                key = list(d.keys())[0]
                if isinstance(key, str) and key.lower() in keys:
                    if key.lower() == 'buy':
                        if self._stats.get('buy'):
                            prev_value = self._stats.get('buy')
                            self._stats.update({
                                'buy': prev_value + d.get(key)
                            })
                        else:
                            self._stats.update({'buy': d.get(key)})
                    else:
                        if self._stats.get('sell'):
                            prev_value = self._stats.get('sell')
                            self._stats.update({
                                'sell': prev_value + d.get(key)
                            })
                        else:
                            self._stats.update({'sell': d.get(key)})
                    operations += 1
                else:
                    raise ValueError("Data is Invalid")
                if isinstance(d.get(key), (int, float)):
                    continue
            else:
                raise ValueError("Data is Invalid")
        self._stats.update({'operations': operations})
        buy = self._stats.get('buy')
        sell = self._stats.get('sell')
        self._stats.update({"net_flow": buy - sell})
        return f"Transaction analysis: {self._stats.get('operations')} " +\
            "operations"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == "high":
            return [
                d for d in data_batch if d.get('sell') > 100
                or d.get('buy') > 100
            ]
        return data_batch


class EventStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        print("Initializing Event Stream...")
        print(f"Stream ID: {stream_id}, Type: System Events")
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list):
            raise ValueError("Data is Invalid")
        events_count = 0
        for event in data_batch:
            if isinstance(event, str):
                if event.lower() == 'error':
                    if self._stats.get('error_count'):
                        prev_value = self._stats.get('error_count')
                        self._stats.update({
                            'error_count': prev_value + 1
                        })
                    else:
                        self._stats.update({
                            'error_count': 1})
                    events_count += 1
            else:
                raise ValueError("Data is Invalid")
        return f"Event analysis: {len(data_batch)} events"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == 'high':
            return [
                d for d in data_batch if d.lower() == 'error'
            ]
        return data_batch


class StreamProcessor():
    def __init__(self) -> None:
        self.streams: List[DataStream] = []

    def add_stream(self, stream: DataStream) -> None:
        self.streams.append(stream)

    def process_streams(self) -> None:
        for stream in self.streams:
            stats = stream.get_stats()
            if stream.__class__.__name__ == "SensorStream":
                print(f"- Sensor data: {stats.get('readings')} readings "
                      "processed")
            elif stream.__class__.__name__ == "TransactionStream":
                print(f"- Transaction data: {stats.get('operations')} "
                      "operations processed")
            elif stream.__class__.__name__ == "EventStream":
                print(f"- Event data: {stats.get('error_count')} "
                      "events processed")

    def filter_streams(self) -> Dict[str, int]:
        result = {
            "sensor_count": 0,
            "transaction_count": 0,
            "events_count": 0
        }
        data = [
            [{'Temp': 22.5}, {"humidity": 65}, {'pressure': 99}],
            [{'buy': 100}, {'sell': 150}, {'buy': 75}],
            ['login', 'error', 'logout']
        ]
        for stream in self.streams:
            if stream.__class__.__name__ == "SensorStream":
                result.update({
                    "sensor_count": len(stream.filter_data(data[0]))
                })
            elif stream.__class__.__name__ == "TransactionStream":
                result.update({
                    "transaction_count": len(stream.filter_data(data[1]))
                })
            elif stream.__class__.__name__ == "EventStream":
                result.update({
                    "events_count": len(stream.filter_data(data[2]))
                })
        return result


def main():
    try:
        sensor = SensorStream('ENSOR_001')
        sensor_data = [{'Temp': 22.5}, {"humidity": 65}, {'pressure': 99}]
        print(f"Processing sensor batch: {sensor_data}")
        m = sensor.process_batch(sensor_data)
        sensor_stats = sensor.get_stats()
        print(f"{m}, avg temp: {sensor_stats.get('avg_temp')}°C\n")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")

    try:
        transaction = TransactionStream('TRANS_001')
        transaction_data = [{'buy': 100}, {'sell': 150}, {'buy': 75}]
        print(f"Processing transaction batch: {transaction_data}")
        m = transaction.process_batch(transaction_data)
        transaction_stats = transaction.get_stats()
        print(f"{m}, net flow: "
              f"{'+' if transaction_stats.get('net_flow') > 0 else ''}" +
              f"{transaction_stats.get('net_flow')} units\n")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")

    try:
        event = EventStream('EVENT_001')
        event_data = ['login', 'error', 'logout']
        print(f"Processing event batch: {event_data}")
        m = event.process_batch(event_data)
        event_stats = event.get_stats()
        print(f"{m}, {event_stats.get('error_count')} error dectected\n")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")

    try:
        print("=== Polymorphic Stream Processing ===")
        print("Processing mixed stream types through unified interface...\n")
        stream_processor = StreamProcessor()
        stream_processor.add_stream(sensor)
        stream_processor.add_stream(transaction)
        stream_processor.add_stream(event)
        print("Batch 1 Results:")
        stream_processor.process_streams()
        print("\nStream filtering active: High-priority data only")
        result = stream_processor.filter_streams()
        print(f"Filtered results: {result.get('sensor_count')} ", end="")
        print(f"critical sensor alerts, {result.get('transaction_count')} "
              "large transaction\n")
        print("All streams processed successfully. Nexus throughput optimal.")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")


if __name__ == '__main__':
    main()

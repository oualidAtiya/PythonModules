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
                d for d in data_batch
                if d.get('temp') is not None and d.get('temp') > 100
                or d.get("humidity") is not None and d.get("humidity") > 100
                or d.get("pressure") is not None and d.get("pressure") > 100
            ]
        return data_batch

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list) or len(data_batch) == 0:
            raise ValueError("Data Should Be No Empty List")
        keys = ['temp', 'humidity', 'pressure']
        temps = []
        read_count = 0
        for d in data_batch:
            if (isinstance(d, dict) and len(d.keys()) == 1):
                key, value = next(iter(d.items()))
                if isinstance(key, str) and key in keys:
                    if (not isinstance(value, (bool))
                       and isinstance(value, (float, int))):
                        if key == 'temp':
                            temps.append(value)
                            if value > 100:
                                print("Extreme Value For Temp is [100]")
                        read_count += 1
                    else:
                        raise ValueError("Value Should Be Number")
                else:
                    raise ValueError("Key is Invalid")
            else:
                raise ValueError("Dict Required And Only One Key Allowed")
        self._stats.update({
            'avg_temp': sum(temps) / len(temps) if len(temps) > 0 else 0,
            'readings': read_count
        })
        return f"Sensor analysis: {self._stats['readings']} readings processed"

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return self._stats


class TransactionStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        print("Initializing Transaction Stream...")
        print(f"Stream ID: {stream_id}, Type: Financial Data")
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list) or len(data_batch) == 0:
            raise ValueError("Data is Invalid")
        keys = ['buy', 'sell']
        operations = 0
        for d in data_batch:
            if (not isinstance(d, dict) or len(d.keys()) != 1):
                raise ValueError("Data is Invalid")
            key, value = next(iter(d.items()))
            key = key.lower()
            if (isinstance(key, str) and key in keys
                and not isinstance(value, bool)
                    and isinstance(value, (int, float))):
                if key == 'buy':
                    if key in self._stats:
                        prev_value = self._stats.get('buy')
                        self._stats.update({
                            'buy': prev_value + value
                        })
                    else:
                        self._stats.update({'buy': value})
                else:
                    if key in self._stats:
                        prev_value = self._stats.get('sell')
                        self._stats.update({
                            'sell': prev_value + value
                        })
                    else:
                        self._stats.update({'sell': value})
                operations += 1
            else:
                raise ValueError("Data is Invalid")

        self._stats.update({'operations': operations})
        buy = self._stats.get('buy', 0)
        sell = self._stats.get('sell', 0)
        self._stats.update({"net_flow": buy - sell})
        return f"Transaction analysis: {self._stats.get('operations')} " +\
            "operations"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == "high":
            return [
                d for d in data_batch
                if d.get('sell') is not None and d.get('sell') > 100
                or d.get('buy') is not None and d.get('buy') > 100
            ]
        return data_batch

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return self._stats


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
            if isinstance(event, str) and event != '' and event != '\0':
                if event.lower() == 'error':
                    if 'error_count' in self._stats:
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
        if 'error_count' not in self._stats:
            self._stats.update({'error_count': 0})
        return f"Event analysis: {len(data_batch)} events"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == 'high':
            return [
                d for d in data_batch
                if d.lower() == 'error'
            ]
        return data_batch

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return self._stats


class StreamProcessor():
    def __init__(self) -> None:
        self.streams: List[DataStream] = []

    def add_stream(self, stream: DataStream) -> None:
        self.streams.append(stream)

    def process_streams(self, data: Any) -> None:
        for i, stream in enumerate(self.streams):
            stats = stream.get_stats()
            stream.process_batch(data[i])

            if stream.__class__.__name__ == "SensorStream":
                print(f"- Sensor data: {stats.get('readings')} readings "
                      "processed")
            elif stream.__class__.__name__ == "TransactionStream":
                print(f"- Transaction data: {stats.get('operations')} "
                      "operations processed")
            elif stream.__class__.__name__ == "EventStream":
                print(f"- Event data: {stats.get('error_count')} "
                      "events processed")

    def filter_streams(self, data: Any) -> Dict[str, int]:
        result = {
            key: 0 for key in ["sensor_count", "transaction_count",
                               "events_count"]}
        for s in self.streams:
            stream_name = s.__class__.__name__
            if stream_name == "SensorStream":
                result.update({
                    "sensor_count": len(s.filter_data(data[0], 'high'))
                })
            elif stream_name == "TransactionStream":
                result.update({
                    "transaction_count": len(s.filter_data(data[1], 'high'))
                })
            elif stream_name == "EventStream":
                result.update({
                    "events_count": len(s.filter_data(data[2], 'high'))
                })
        return result


def main() -> None:
    try:
        sensor = SensorStream('SENSOR_001')
        sensor_data = [{"temp": 22.5}, {"humidity": 65}, {'pressure': 1013}]
        print(f"Processing sensor batch: {sensor_data}")
        m = sensor.process_batch(sensor_data)
        sensor_stats = sensor.get_stats()
        print(f"{m}, avg temp: {sensor_stats.get('avg_temp')}°C\n")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")
        return None

    try:
        transaction = TransactionStream('TRANS_001')
        transaction_data = [{'buy': 100}, {'buy': 0}, {'buy': 200}]
        print(f"Processing transaction batch: {transaction_data}")
        m = transaction.process_batch(transaction_data)
        transaction_stats = transaction.get_stats()
        print(f"{m}, net flow: "
              f"{'+' if transaction_stats.get('net_flow') > 0 else ''}" +
              f"{transaction_stats.get('net_flow')} units\n")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")
        return None

    try:
        event = EventStream('EVENT_001')
        event_data = ['logged', 'error', 'info']
        print(f"Processing event batch: {event_data}")
        m = event.process_batch(event_data)
        event_stats = event.get_stats()
        print(f"{m}, {event_stats.get('error_count')} error dectected\n")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")
        return None

    try:
        print("=== Polymorphic Stream Processing ===")
        print("Processing mixed stream types through unified interface...\n")
        data = [
            [{'temp': 5000}, {"humidity": 5000}, {'pressure': 99}],
            [{'buy': 10}, {'sell': 500}, {'buy': 600}],
            ['login', 'error', 'logout']
        ]
        stream_processor = StreamProcessor()
        stream_processor.add_stream(sensor)
        stream_processor.add_stream(transaction)
        stream_processor.add_stream(event)
        print("Batch 1 Results:")
        stream_processor.process_streams(data)
        print("\nStream filtering active: High-priority data only")
        result = stream_processor.filter_streams(data)
        print(f"Filtered results: {result.get('sensor_count')} ", end="")
        print(f"critical sensor alerts, {result.get('transaction_count')} "
              "large transaction\n")
        print("All streams processed successfully. Nexus throughput optimal.")
    except Exception as e:
        print(f"Type: {e.__class__.__name__}, {e}")


if __name__ == '__main__':
    main()

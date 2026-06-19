from confluent_kafka import Producer


class KafkaEventPublisher:
    def __init__(self, producer: Producer):
        self._producer = producer

    def publish(self, topic: str, payload: bytes) -> None:
        self._producer.produce(topic, payload)
        self._producer.poll(0)

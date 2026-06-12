from confluent_kafka import Consumer


def confluent_consumer():
    
    conf = {
        "bootstrap.servers": "localhost:9092",
        "group.id": "g1",
        "auto.offset.reset": "earliest"
    }

    consumer = Consumer(conf)

    consumer.subscribe(["orders"])

    print("Waiting for messages...")

    try:
        while True:
            msg = consumer.poll(1.0)  # Timeout of 1 second

            if msg is None:
                continue

            if msg.error():
                print("Error:", msg.error())
                continue

            print(f"Topic: {msg.topic()} | Partition: {msg.partition()} | Value: {msg.value().decode('utf-8')}")

    except KeyboardInterrupt:
        pass

    finally:
        consumer.close()

def kafka_consumer():
    # Placeholder for Kafka consumer implementation using kafka-python
    pass

confluent_consumer()

print( "Kafka consumer has stopped.")
from confluent_kafka import Producer

def confluent_producer():    
    conf = {
        "bootstrap.servers": "localhost:9092",
        # "group.id": "g1",
        # "auto.offset.reset": "earliest"
    }

    producer = Producer(conf)

    producer.produce("orders", key="order1", value="Order details for order2")
    producer.flush()  # Ensure all messages are sent before exiting
    print("Message sent to topic 'orders'")

confluent_producer()
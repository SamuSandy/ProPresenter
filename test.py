from pp7stubs import presentation_pb2

with open('example.pro', 'rb') as f:
    serialized_data = f.read()

presentation = presentation_pb2.Presentation()
presentation.ParseFromString(serialized_data)

#Cues print(presentation.ListFields())
print(presentation.cues.index(1))

with open("test.pro", "wb") as file:
    file.write(presentation.SerializeToString())
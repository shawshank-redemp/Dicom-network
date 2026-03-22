from pynetdicom import AE, evt
from pynetdicom.sop_class import CTImageStorage

# Function to handle incoming images
def handle_store(event):
    
    ds = event.dataset
    ds.file_meta = event.file_meta

    filename = "received_scan.dcm"
    ds.save_as(filename)

    print("Image received and saved as:", filename)

    return 0x0000


handlers = [(evt.EVT_C_STORE, handle_store)]

ae = AE()
ae.add_supported_context(CTImageStorage)

print("Receiver running on port 11112...")

ae.start_server(("0.0.0.0", 11112), evt_handlers=handlers)
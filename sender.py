from pynetdicom import AE
from pynetdicom.sop_class import CTImageStorage
import pydicom

# =========================
# RECEIVER CONFIGURATION
# =========================

# Receiver IP
SERVER_IP = "127.0.0.1"

# Receiver Port
SERVER_PORT = 11112

# DICOM file to send
FILE_PATH = "scan.dcm"


# =========================
# CREATE APPLICATION ENTITY
# =========================

ae = AE()

# Add presentation context
ae.add_requested_context(CTImageStorage)

# =========================
# READ DICOM FILE
# =========================

dataset = pydicom.dcmread(FILE_PATH)

print("Connecting to receiver...")

# =========================
# ESTABLISH CONNECTION
# =========================

assoc = ae.associate(SERVER_IP, SERVER_PORT)

if assoc.is_established:

    print("Connection established")

    print("Sending DICOM file...")

    status = assoc.send_c_store(dataset)

    if status:
        print("Image sent successfully!")
    else:
        print("Failed to send image")

    assoc.release()

else:
    print("Connection failed")
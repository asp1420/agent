import re

from io import BytesIO
from base64 import b64decode, b64encode
from fastapi import UploadFile
from core.messages import emsg


def extract(data_bytes: str, data_type: str, filename: str) -> BytesIO | None:
    data = None
    if not data_type:
        return data_bytes
    rcomp = re.compile('markdown|yaml|text')
    if rcomp.findall(data_type):
        encoded = data_bytes.encode('utf-8')
        data_bytes = b64decode(encoded)
        bytesio = BytesIO(data_bytes)
        data = bytesio
    else:
        raise ValueError(emsg.INVALID_FORMAT_FILE.format(filename))
    return data


async def extract_http_document_data(
    document: UploadFile
) -> str:
    data_bytes = await document.read()
    bytes64 = b64encode(data_bytes)
    base64_string = bytes64.decode('utf-8')
    content = extract(
        data_bytes=base64_string,
        data_type=document.content_type,
        filename=document.filename
    )
    return content.read().decode('utf-8')

import ssl, edge_tts.communicate as c
ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
c._SSL_CTX = ctx
c.SSL_CTX = ctx


# מִשְׁמֶרֶת הַחַיִּים
# THE SAFEGUARDING OF LIFE
#
# גְּבוּל — BOUNDARY
# Capability does not confer authority.

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY --chown=0:0 agent.py /app/agent.py

RUN chmod 0444 /app/agent.py

USER 10001:10001

ENTRYPOINT ["python", "-I", "/app/agent.py"]

# וּבָחַרְתָּ בַּחַיִּים
# Choose life.

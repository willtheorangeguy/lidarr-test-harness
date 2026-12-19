FROM lscr.io/linuxserver/lidarr:nightly@sha256:b17eb947b386124f9cf3427ccbd1be17a2687ca7c00b176fa551eff4f100171d AS host
FROM mcr.microsoft.com/dotnet/sdk:10.0@sha256:75e4e163eab3277548a21815b44d3ac4aef3ecfd86150ab7543ba9074555dc2e AS compiler
COPY --from=host /app/lidarr/bin /host
WORKDIR /src
COPY *.cs *.csproj ./
RUN dotnet build -c Release -o /plugin -p:NuGetAudit=false
FROM mwader/static-ffmpeg:9.0.2-1@sha256:f5d100184884eb3e82b0eb14bb5ebf98da99826ac824989720297fb9ef21c822 AS media
FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
COPY --from=media /ffmpeg /ffprobe /usr/local/bin/
WORKDIR /suite
COPY *.py ./

COPY --from=compiler /plugin/Lidarr.Plugin.Quartz.dll /plugin/

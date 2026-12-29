#!/usr/bin/env bash
# Checks that every image tag and chart version pinned in this chapter still
# exists upstream. Read-only: it asks the registries, it pulls nothing.
# Chapter 11.
#
# Run it on the admin machine before the build:
#   ./check-versions.sh
# Every line must say OK. Kubernetes releases are checked separately, against
# the Supervisor: `kubectl get kr`.

images="
ghcr.io/storax/kubedoom:0.6.0
docker.io/library/postgres:18.7
docker.io/library/busybox:1.37.0
docker.io/nginx/nginx-unprivileged:1.30.8-alpine-slim
docker.io/nginx/nginx-unprivileged:1.30.9-alpine-slim
docker.io/curlimages/curl:8.24.0
docker.io/louislam/uptime-kuma:2.5.3
ghcr.io/netapp/harvest:26.11.0-1
"
accept='Accept: application/vnd.oci.image.index.v1+json, application/vnd.docker.distribution.manifest.list.v2+json, application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.v2+json'
fail=0
for ref in $images; do
  host=${ref%%/*}; rest=${ref#*/}; repo=${rest%%:*}; tag=${rest##*:}
  if [ "$host" = "docker.io" ]; then
    tokurl="https://auth.docker.io/token?service=registry.docker.io&scope=repository:$repo:pull"; api="https://registry-1.docker.io"
  else
    tokurl="https://$host/token?scope=repository:$repo:pull"; api="https://$host"
  fi
  token=$(curl -fsS -m 20 "$tokurl" | sed -n 's/.*"token":"\([^"]*\)".*/\1/p')
  code=$(curl -s -m 20 -o /dev/null -w '%{http_code}' -H "Authorization: Bearer $token" -H "$accept" "$api/v2/$repo/manifests/$tag")
  if [ "$code" = "200" ]; then echo "OK       image  $ref"; else echo "MISSING  image  $ref  (HTTP $code)"; fail=1; fi
done

if command -v helm >/dev/null; then
  chart() {  # name, reference, version, expected application version (optional)
    out=$(helm show chart "$2" --version "$3" 2>/dev/null)
    ver=$(echo "$out" | sed -n 's/^version: *//p' | tr -d '"')
    app=$(echo "$out" | sed -n 's/^appVersion: *//p' | tr -d '"')
    if [ "$ver" = "$3" ] && { [ -z "${4:-}" ] || [ "$app" = "$4" ]; }; then
      echo "OK       chart  $1 $ver (application $app)"
    else
      echo "MISSING  chart  $1 $3 (got version '${ver:-nothing}', application '${app:-nothing}')"; fail=1
    fi
  }
  chart grafana     grafana-community/grafana           15.7.0  13.4.1
  chart prometheus  prometheus-community/prometheus     31.3.3  v3.17.0
  chart harvest     oci://ghcr.io/netapp/charts/harvest 26.11.0
else
  echo "SKIPPED  charts (helm is not installed yet)"
fi
[ "$fail" = 0 ] && echo "All pinned versions found." || { echo "Something is missing: do not start the build."; exit 1; }

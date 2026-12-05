# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:496810e9b6b45ac80906a2af3dba161307fb28ad068d4026fd00a827882a4a32
COPY . $SRC/kyberlib-sdk-python
WORKDIR $SRC/kyberlib-sdk-python
COPY .clusterfuzzlite/build.sh $SRC/

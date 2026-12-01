FROM --platform=linux/arm64 python:3.9
WORKDIR /src
ADD bash_setting /root/.bashrc
ADD clone_repos.sh /src
ADD qiskit-aqua-0.9-requirements.txt /src/
RUN chmod -R +x /src
RUN apt-get update \
    && apt-get install -y vim build-essential tree procps parallel libhdf5-dev python3-dev
RUN /src/clone_repos.sh
RUN pip install --upgrade pip setuptools wheel
RUN pip install cython numpy
RUN pip install --use-deprecated=legacy-resolver -r qiskit-aqua-0.9-requirements.txt
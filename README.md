# mini rag

## Requirements

### install python using miniconda

1. download and install miniconda

2.

```bash
$conda create -n mini-rag python=3.8
```

3. activate environment

```bash
$conda activate mini-rag
```

##Installation

###Install the required packages

```bash
$pip install -r requirements.txt
```

### Setup the environment variables

```bash
$ cp .env.example.env

set your enviornment variables in the .env file. Like 'OPENAI_API_KEY' value.




```

## Run the FastAPI server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

#Instructions goes here
#baseimage is our starting point
FROM python:3.13.9

# 2. Set working directory inside container
#Tells docker to start in the working directory
WORKDIR /app

# 3. Copy dependency file
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy Python script into container
#This command specifically copies all the files and folders into the docker image
COPY . .

# 6. Run the Python script
#The CMD keyword is used to "execute" the container
CMD ["python", "flappyBird.py"]
# 1. Start with a lightweight Python base image
FROM python:3.12-slim

# 2. Prevent Python from writing .pyc files & buffer logs directly to terminal
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set working directory inside the container
WORKDIR /app

# 4. Copy & install dependencies first (speeds up future rebuilds via caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your Django project into /app
COPY . .

# 6. Document that the container listens on port 8000
EXPOSE 8000

# 7. Start Django dev server accessible from outside the container (0.0.0.0)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
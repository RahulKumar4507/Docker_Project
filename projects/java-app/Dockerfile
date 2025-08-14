# pull the bse imge which gives all reuqired tools and libraries
FROM openjdk:17-jdk-alpine

# Create a folder where the app code will be stored
WORKDIR /app

# Copy the sourse code from Host machine to your container 
COPY src/Main.java .

# Compile the application code
RUN javac Main.java

# Run the application
CMD ["java", "Main"]

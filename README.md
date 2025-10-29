# AutoApply AI

**Developed by Natnael Sintayehu (Ethel Technologies)**

AutoApply AI is a powerful tool designed to automate the job application process. It helps users find relevant job opportunities and automatically applies to them, saving time and effort in the job search.

## How it Works

The project consists of a web interface where users can input their personal information (name, email, resume) and browse for job postings. The core of the application is a machine learning model that scores the compatibility between a user's resume and a job description, helping to identify the most suitable job opportunities.

When a user chooses to apply for a job, the system automates the entire process:

1.  **Job Scoring**: The backend, built with FastAPI, uses a sentence-transformer model to calculate a "fit score" between the user's resume and the job description.
2.  **Automated Application**: A background worker, using Playwright, navigates to the job application page, fills in the user's information, and submits the application.
3.  **Application Tracking**: The user can monitor the status of their applications through the web interface, which provides real-time updates and screenshots of the submitted applications.

## Key Features

*   **Automated Job Application**: Automatically fills and submits job applications.
*   **AI-Powered Job Matching**: Uses a machine learning model to score and rank job opportunities based on resume compatibility.
*   **Application Tracking**: Provides a dashboard to track the status of all submitted applications.
*   **Web-Based Interface**: A user-friendly interface for managing job applications.

## Tech Stack

*   **Frontend**: React, Axios
*   **Backend**: FastAPI, Python
*   **Database**: PostgreSQL
*   **Task Queue**: Redis, RQ (Redis Queue)
*   **Browser Automation**: Playwright
*   **Machine Learning**: sentence-transformers, scikit-learn

## Getting Started

### Prerequisites

*   Docker
*   Docker Compose

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/autoapply-ai.git
    cd autoapply-ai
    ```
2.  **Set up environment variables:**
    Create a `.env` file in the root directory of the project by copying the example file:
    ```bash
    cp .env.example .env
    ```
    Update the `.env` file with your PostgreSQL database credentials.

3.  **Build and run the application:**
    ```bash
    docker-compose up --build
    ```

4.  **Access the application:**
    *   **Frontend**: `http://localhost:3000`
    *   **Backend API**: `http://localhost:8000/docs`

## Future Enhancements

This project has a solid foundation and can be extended with several features to make it even more powerful:

*   **Support for More Job Boards**: Integrate with popular job boards like LinkedIn, Indeed, and Glassdoor to automatically find and apply for jobs.
*   **Advanced AI Capabilities**:
    *   **Resume Tailoring**: Automatically tailor the user's resume to match the specific requirements of each job description.
    *   **Cover Letter Generation**: Generate personalized cover letters for each application.
    *   **Interview Scheduling**: Integrate with calendar APIs to automatically schedule interviews.
*   **Improved User Experience**:
    *   **Enhanced Dashboard**: Provide more detailed analytics and insights into the job application process.
    *   **Browser Extension**: Create a browser extension to easily import job postings from any website.
*   **Deployment**:
    *   **Production-Ready Deployment**: Add configurations for deploying the application to a cloud provider like AWS, Google Cloud, or Azure.

# Automated MLOps Pipeline for Wellness Tourism Package Purchase Prediction

## Business Context

**"Visit with Us"**, a leading travel company, is revolutionizing the **tourism industry** by leveraging data-driven strategies to optimize operations and customer engagement. While introducing a new package offering, such as the **Wellness Tourism Package**, the company faces challenges in targeting the right customers efficiently. The manual approach to identifying potential customers is inconsistent, time-consuming, and prone to errors, leading to missed opportunities and suboptimal campaign performance.

To address these issues, the company aims to implement a scalable and automated system that integrates customer data, predicts potential buyers, and enhances decision-making for marketing strategies. By utilizing an **MLOps pipeline**, the company seeks to achieve seamless integration of data preprocessing, model development, deployment, and CI/CD practices for continuous improvement. This system will ensure efficient targeting of customers, timely updates to the predictive model, and adaptation to evolving customer behaviors, ultimately driving growth and customer satisfaction.

---

## Objective

The primary objective of this project is to **design and deploy an end-to-end MLOps pipeline** that predicts whether a customer is likely to purchase the **Wellness Tourism Package** before being contacted by the marketing team.

The pipeline will include data cleaning, preprocessing, transformation, model building, training, evaluation, and deployment, ensuring consistent performance and scalability. By leveraging GitHub Actions for CI/CD integration, the system will enable automated updates, streamline model deployment, and improve operational efficiency. This robust predictive solution will empower policymakers to make data-driven decisions, enhance marketing strategies, and effectively target potential customers, thereby driving customer acquisition and business growth.

---

## Data Description

The dataset consists of **customer demographics and interaction attributes** used to predict the likelihood of purchasing the Wellness Tourism Package.

### Target Variable

* **ProdTaken**: Indicates whether the customer purchased the package

  * `0` – No
  * `1` – Yes

---

### Customer Details

* **CustomerID**: Unique identifier for each customer
* **Age**: Age of the customer
* **TypeofContact**: Mode of contact (Company Invited / Self Inquiry)
* **CityTier**: City category based on development and population (Tier 1, Tier 2, Tier 3)
* **Occupation**: Customer’s profession (Salaried, Freelancer, etc.)
* **Gender**: Gender of the customer
* **NumberOfPersonVisiting**: Total number of people traveling with the customer
* **PreferredPropertyStar**: Preferred hotel star rating
* **MaritalStatus**: Marital status (Single, Married, Divorced)
* **NumberOfTrips**: Average number of annual trips
* **Passport**: Passport availability (0: No, 1: Yes)
* **OwnCar**: Car ownership (0: No, 1: Yes)
* **NumberOfChildrenVisiting**: Number of children below 5 years
* **Designation**: Job designation
* **MonthlyIncome**: Monthly income of the customer

---

### Customer Interaction Data

* **PitchSatisfactionScore**: Customer satisfaction score for the sales pitch
* **ProductPitched**: Product pitched to the customer
* **NumberOfFollowups**: Number of follow-ups after the sales pitch
* **DurationOfPitch**: Duration (in minutes) of the sales pitch

---

## Project Scope

* **Model Building**: Data prepartion and model buldiling pipeline
* **Deployement**: Preparing dockerfile, streamlit app and dependency handling file in a deployment folder
* **Hosting**: Transfer deployment folder contents to hugging face space
* **MLOps Pipeline with Github Actions Workflow**: YAML workflow file preparation and pushing to git hub
* **Output Evaluation**: Screenshots of github and hugging face to show successful deployment

---
## Technology Stack

* **Programming Language**: Python
* **Machine Learning**: Scikit-learn
* **Version Control**: Git & GitHub
* **CI/CD Automation**: GitHub Actions
* **MLOps Practices**: Automated training, testing, and CICD deployment readiness

---

## Business Impact

The implemented predictive MLOps framework delivers the following business benefits:

* Improved accuracy in identifying customers with a high likelihood of purchase
* Reduced dependency on manual processes, increasing operational efficiency
* Enhanced effectiveness of marketing campaigns
* Scalable and reproducible deployment of machine learning models
* Greater agility in responding to changing customer patterns

---

## Conclusion

The implementation of an automated MLOps pipeline enables **Visit with Us** to optimize marketing strategies, improve precision in customer targeting, and support long-term business growth. This project highlights how MLOps principles can be effectively applied to solve real-world problems within the tourism sector.

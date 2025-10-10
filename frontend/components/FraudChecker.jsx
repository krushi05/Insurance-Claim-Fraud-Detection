import React, { useState } from "react";

const FIELDS_CONFIG = [
  { name: "months_as_customer", label: "Months as Customer", type: "number" },
  { name: "age", label: "Age", type: "number" },
  { name: "policy_deductable", label: "Policy Deductible", type: "number" },
  { name: "policy_annual_premium", label: "Policy Annual Premium", type: "number" },
  { name: "umbrella_limit", label: "Umbrella Limit", type: "number" },
  { 
    name: "insured_sex", 
    label: "Insured Sex", 
    type: "select",
    options: ["MALE", "FEMALE"]
  },
  { 
    name: "insured_education_level", 
    label: "Education Level", 
    type: "select",
    options: ["High School", "Associate", "College", "Masters", "MD", "PhD", "JD"]
  },
  { 
    name: "insured_occupation", 
    label: "Occupation", 
    type: "select",
    options: ["craft-repair", "machine-op-inspct", "sales", "armed-forces", "tech-support", "prof-specialty", "other-service", "exec-managerial", "priv-house-serv", "protective-serv", "handlers-cleaners", "farming-fishing", "transport-moving", "adm-clerical"]
  },
  { 
    name: "insured_hobbies", 
    label: "Hobbies", 
    type: "select",
    options: ["chess", "cross-fit", "sleeping", "reading", "board-games", "hiking", "exercise", "movies", "golf", "camping", "dancing", "kayaking", "yachting", "bungie-jumping", "base-jumping", "polo", "basketball", "video-games"]
  },
  { 
    name: "incident_type", 
    label: "Incident Type", 
    type: "select",
    options: ["Single Vehicle Collision", "Vehicle Theft", "Multi-vehicle Collision", "Parked Car"]
  },
  { 
    name: "collision_type", 
    label: "Collision Type", 
    type: "select",
    options: ["Side Collision", "Rear Collision", "Front Collision", "?"]
  },
  { 
    name: "incident_severity", 
    label: "Incident Severity", 
    type: "select",
    options: ["Minor Damage", "Major Damage", "Total Loss", "Trivial Damage"]
  },
  { 
    name: "authorities_contacted", 
    label: "Authorities Contacted", 
    type: "select",
    options: ["Police", "Fire", "Ambulance", "Other", "None"]
  },
  { name: "number_of_vehicles_involved", label: "Vehicles Involved", type: "number" },
  { 
    name: "property_damage", 
    label: "Property Damage", 
    type: "select",
    options: ["YES", "NO", "?"]
  },
  { name: "bodily_injuries", label: "Bodily Injuries", type: "number" },
  { name: "witnesses", label: "Witnesses", type: "number" },
  { 
    name: "police_report_available", 
    label: "Police Report Available", 
    type: "select",
    options: ["YES", "NO", "?"]
  },
  { name: "total_claim_amount", label: "Total Claim Amount", type: "number" },
  { name: "injury_claim", label: "Injury Claim", type: "number" },
  { name: "property_claim", label: "Property Claim", type: "number" },
  { name: "vehicle_claim", label: "Vehicle Claim", type: "number" },
  { name: "auto_make", label: "Auto Make", type: "text" },
  { name: "auto_model", label: "Auto Model", type: "text" },
  { name: "auto_year", label: "Auto Year", type: "number" }
];

const FraudChecker = () => {
  const [formData, setFormData] = useState(
    FIELDS_CONFIG.reduce((acc, field) => ({ ...acc, [field.name]: "" }), {})
  );
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [activeModel, setActiveModel] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handlePredict = async (algorithm, modelName) => {
    setLoading(true);
    setResult(null);
    setActiveModel(modelName);

    try {
      const res = await fetch(`http://127.0.0.1:5000/predict/${algorithm}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });

      if (!res.ok) {
        const errorData = await res.json();
        throw new Error(errorData.error || "Request failed");
      }

      const data = await res.json();
      console.log("Backend response:", data);

      // Compute correct confidence
      const prob = data.probability;
      let confidence;
      let isFraud = false;

      if (data.prediction.toLowerCase().includes("fraud") && 
          !data.prediction.toLowerCase().includes("not")) {
        isFraud = true;
        confidence = prob * 100;
      } else {
        confidence = (1 - prob) * 100;
      }

      setResult({
        success: true,
        isFraud,
        confidence,
        model: modelName,
      });
    } catch (err) {
      setResult({
        success: false,
        error: err.message,
        model: modelName,
      });
    }
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-6">
      <div className="max-w-4xl mx-auto">
        <div className="bg-white rounded-lg shadow-xl p-8">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">
            Insurance Fraud Detection System
          </h1>
          <p className="text-gray-600 mb-8">
            Enter claim details to check for potential fraud
          </p>

          <div className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {FIELDS_CONFIG.map((field) => (
                <div key={field.name} className="flex flex-col">
                  <label className="text-sm font-medium text-gray-700 mb-1">
                    {field.label}
                  </label>
                  {field.type === "select" ? (
                    <select
                      name={field.name}
                      value={formData[field.name]}
                      onChange={handleChange}
                      className="px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
                      required
                    >
                      <option value="">Select...</option>
                      {field.options.map((opt) => (
                        <option key={opt} value={opt}>
                          {opt}
                        </option>
                      ))}
                    </select>
                  ) : (
                    <input
                      type={field.type}
                      name={field.name}
                      value={formData[field.name]}
                      onChange={handleChange}
                      className="px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
                      required
                    />
                  )}
                </div>
              ))}
            </div>
          </div>

          <div className="mt-8 flex flex-wrap gap-4 justify-center">
            <button
              onClick={() => handlePredict("naive_bayes", "Naive Bayes")}
              disabled={loading}
              className="px-6 py-3 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors shadow-md"
            >
              {loading && activeModel === "Naive Bayes"
                ? "Processing..."
                : "Check with Naive Bayes"}
            </button>

            <button
              onClick={() =>
                handlePredict("logistic_regression", "Logistic Regression")
              }
              disabled={loading}
              className="px-6 py-3 bg-green-600 text-white font-semibold rounded-lg hover:bg-green-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors shadow-md"
            >
              {loading && activeModel === "Logistic Regression"
                ? "Processing..."
                : "Check with Logistic Regression"}
            </button>

            <button
              onClick={() => handlePredict("random_forest", "Random Forest")}
              disabled={loading}
              className="px-6 py-3 bg-purple-600 text-white font-semibold rounded-lg hover:bg-purple-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors shadow-md"
            >
              {loading && activeModel === "Random Forest"
                ? "Processing..."
                : "Check with Random Forest"}
            </button>
          </div>

          {result && (
            <div className="mt-8">
              {result.success ? (
                <div className="bg-gradient-to-r from-blue-50 to-indigo-50 border-l-4 border-indigo-500 p-6 rounded-lg">
                  <div className="flex items-start gap-3">
                    <div className="text-2xl">✓</div>
                    <div className="flex-1">
                      <h3 className="text-lg font-semibold text-gray-800 mb-2">
                        Analysis Result - {result.model}
                      </h3>
                      <p className="text-2xl font-bold mb-2">
                        {result.isFraud ? (
                          <span className="text-red-600">
                            Insurance Claim IS Fraud
                          </span>
                        ) : (
                          <span className="text-green-600">
                            Insurance Claim is NOT Fraud
                          </span>
                        )}
                      </p>
                      <p className="text-gray-700">
                        Confidence Level:{" "}
                        <span className="font-semibold">
                          {result.confidence.toFixed(1)}%
                        </span>
                      </p>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="bg-red-50 border-l-4 border-red-500 p-6 rounded-lg">
                  <div className="flex items-start gap-3">
                    <div className="text-2xl">⚠</div>
                    <div>
                      <h3 className="text-lg font-semibold text-gray-800 mb-1">
                        Error - {result.model}
                      </h3>
                      <p className="text-red-700">{result.error}</p>
                    </div>
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default FraudChecker;

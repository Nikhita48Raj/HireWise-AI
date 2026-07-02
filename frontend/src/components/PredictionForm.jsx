import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

export default function PredictionForm() {

    const navigate = useNavigate();

    const [formData, setFormData] = useState({
        age: 21,
        gender: "Male",
        cgpa: 8.5,
        branch: "CSE",
        college_tier: "Tier 1",
        internships_count: 2,
        projects_count: 3,
        certifications_count: 2,
        coding_skill_score: 85,
        aptitude_score: 80,
        communication_skill_score: 82,
        logical_reasoning_score: 81,
        hackathons_participated: 2,
        github_repos: 5,
        linkedin_connections: 300,
        mock_interview_score: 75,
        attendance_percentage: 90,
        backlogs: 0,
        extracurricular_score: 70,
        leadership_score: 75,
        volunteer_experience: "Yes",
        sleep_hours: 7,
        study_hours_per_day: 4
    });

    const handleChange = (e) => {

        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });

    };

    const handleSubmit = async (e) => {

        e.preventDefault();

        try {

            const response = await api.post("/predict", formData);

            navigate("/results", {
                state: response.data
            });

        }

        catch (err) {

            console.error(err);
            alert("Prediction failed.");

        }

    };

    return (

        <form
            onSubmit={handleSubmit}
            className="max-w-3xl mx-auto space-y-6"
        >

            <div>

                <label className="block mb-2">
                    CGPA
                </label>

                <input
                    type="number"
                    step="0.01"
                    name="cgpa"
                    value={formData.cgpa}
                    onChange={handleChange}
                    className="w-full rounded-lg bg-slate-800 p-3"
                />

            </div>

            <div>

                <label className="block mb-2">
                    Projects
                </label>

                <input
                    type="number"
                    name="projects_count"
                    value={formData.projects_count}
                    onChange={handleChange}
                    className="w-full rounded-lg bg-slate-800 p-3"
                />

            </div>

            <button
                className="bg-blue-600 px-8 py-3 rounded-lg hover:bg-blue-500"
            >

                Predict Placement

            </button>

        </form>

    );

}
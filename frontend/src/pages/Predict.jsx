import Navbar from "../components/Navbar";
import PredictionForm from "../components/PredictionForm";

export default function Predict() {

    return (

        <div className="min-h-screen bg-slate-950 text-white">

            <Navbar />

            <div className="pt-32 px-6">

                <h1 className="text-5xl text-center font-bold">

                    Placement Prediction

                </h1>

                <p className="text-center mt-4 text-slate-400">

                    Fill in your academic profile.

                </p>

                <div className="mt-16">

                    <PredictionForm />

                </div>

            </div>

        </div>

    );

}
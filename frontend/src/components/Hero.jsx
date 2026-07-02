import { Link } from "react-router-dom";

export default function Hero() {
    return (
        <section className="min-h-screen flex flex-col justify-center items-center text-center px-6">

            <h1 className="text-7xl font-bold">

                HireWise AI

            </h1>

            <p className="mt-6 text-2xl text-slate-400">

                AI Career Intelligence Platform

            </p>

            <p className="mt-8 max-w-3xl text-lg text-slate-300 leading-8">

                Predict placement chances using Machine Learning,
                understand your strengths,
                identify weak areas,
                and receive intelligent recommendations to improve your career profile.

            </p>

            <Link to="/predict">

                <button className="mt-12 bg-blue-600 hover:bg-blue-500 transition px-8 py-4 rounded-xl text-lg font-semibold">

                    Get Started

                </button>

            </Link>

        </section>
    );
}
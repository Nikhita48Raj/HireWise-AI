import { Link } from "react-router-dom";

export default function Home() {
    return (
        <div className="min-h-screen bg-slate-950 text-white">

            <section className="flex min-h-screen flex-col items-center justify-center px-6">

                <h1 className="text-7xl font-bold">

                    HireWise AI

                </h1>

                <p className="mt-5 text-2xl text-slate-400">

                    AI Career Intelligence Platform

                </p>

                <p className="mt-8 max-w-3xl text-center text-lg leading-8 text-slate-300">

                    Predict your placement chances,
                    discover your strengths,
                    identify skill gaps,
                    and receive personalized AI-powered career recommendations.

                </p>

                <Link to="/predict">

                    <button
                        className="
                        mt-12
                        rounded-xl
                        bg-blue-600
                        px-8
                        py-4
                        text-lg
                        font-semibold
                        transition
                        hover:bg-blue-500
                        "
                    >
                        Get Started
                    </button>

                </Link>

            </section>

        </div>
    );
}
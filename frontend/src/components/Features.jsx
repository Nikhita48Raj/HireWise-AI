import FeatureCard from "./FeatureCard";

export default function Features() {
    return (

        <section className="py-24 bg-slate-900">

            <h2 className="text-center text-4xl font-bold">

                Features

            </h2>

            <div className="max-w-7xl mx-auto grid md:grid-cols-2 lg:grid-cols-4 gap-8 mt-16 px-8">

                <FeatureCard
                    icon="🎯"
                    title="Placement Prediction"
                    description="Predict placement chances using ML."
                />

                <FeatureCard
                    icon="📊"
                    title="Skill Gap Analysis"
                    description="Identify weaknesses."
                />

                <FeatureCard
                    icon="🤖"
                    title="AI Career Mentor"
                    description="Receive AI recommendations."
                />

                <FeatureCard
                    icon="📄"
                    title="Resume Analysis"
                    description="Analyze resumes automatically."
                />

            </div>

        </section>

    );
}
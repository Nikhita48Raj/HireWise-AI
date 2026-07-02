export default function FeatureCard({ icon, title, description }) {
    return (
        <div className="bg-slate-900 rounded-2xl p-8 border border-slate-800 hover:border-blue-500 transition">

            <div className="text-5xl">

                {icon}

            </div>

            <h2 className="mt-6 text-2xl font-semibold">

                {title}

            </h2>

            <p className="mt-4 text-slate-400">

                {description}

            </p>

        </div>
    );
}
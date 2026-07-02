import { Link } from "react-router-dom";

export default function Navbar() {
    return (
        <nav className="fixed top-0 w-full bg-slate-950/80 backdrop-blur-md border-b border-slate-800 z-50">
            <div className="max-w-7xl mx-auto px-8 py-4 flex justify-between items-center">

                <h1 className="text-2xl font-bold text-blue-500">
                    HireWise AI
                </h1>

                <div className="space-x-8">

                    <Link
                        className="hover:text-blue-400 transition"
                        to="/"
                    >
                        Home
                    </Link>

                    <Link
                        className="hover:text-blue-400 transition"
                        to="/predict"
                    >
                        Predict
                    </Link>

                </div>

            </div>
        </nav>
    );
}
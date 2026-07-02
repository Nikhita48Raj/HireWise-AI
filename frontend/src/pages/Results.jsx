import { useLocation } from "react-router-dom";
import Navbar from "../components/Navbar";

export default function Results() {

    const location = useLocation();

    const result = location.state;

    return (

        <div className="min-h-screen bg-slate-950 text-white">

            <Navbar />

            <div className="pt-32 text-center">

                <h1 className="text-5xl font-bold">

                    Prediction Result

                </h1>

                <div className="mt-16 text-2xl">

                    <pre>

                        {JSON.stringify(result, null, 2)}

                    </pre>

                </div>

            </div>

        </div>

    );

}
import joblib

model = joblib.load(
    "model/phishing_model.pkl"
)


def extract_features(url):

    return [[
        len(url),
        url.count("."),
        url.count("-"),
        int("https" in url),
        int("login" in url.lower()),
        int("secure" in url.lower()),
        int("verify" in url.lower())
    ]]


def predict_url(url):

    features = extract_features(url)

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0]

    confidence = round(
        max(probability) * 100,
        2
    )

    if prediction == 1:

        return {
            "status": "PHISHING 🚨",
            "confidence": confidence
        }

    return {
        "status": "SAFE ✅",
        "confidence": confidence
    }
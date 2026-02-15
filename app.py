from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid
from datetime import datetime


def create_app() -> Flask:
    app = Flask(__name__)
    CORS(app)

    # Demo in-memory data store
    demo_buses = [
        # Delhi routes
        {
            "id": "BUS-DEL-MUM-001",
            "operator": "UniGo Express",
            "from_city": "Delhi",
            "to_city": "Mumbai",
            "departure_time": "08:00",
            "arrival_time": "22:30",
            "duration": "14h 30m",
            "price": 1499,
            "rating": 4.5,
            "seats_left": 12,
            "amenities": ["AC", "WiFi", "Water", "Charging"]
        },
        {
            "id": "BUS-DEL-MUM-002",
            "operator": "MetroLine",
            "from_city": "Delhi",
            "to_city": "Mumbai",
            "departure_time": "21:00",
            "arrival_time": "11:00",
            "duration": "14h 0m",
            "price": 1299,
            "rating": 4.2,
            "seats_left": 5,
            "amenities": ["AC", "Blanket", "Charging"]
        },
        {
            "id": "BUS-DEL-JAI-003",
            "operator": "Raj Travels",
            "from_city": "Delhi",
            "to_city": "Jaipur",
            "departure_time": "07:30",
            "arrival_time": "13:00",
            "duration": "5h 30m",
            "price": 499,
            "rating": 4.0,
            "seats_left": 20,
            "amenities": ["AC", "Water"]
        },
        {
            "id": "BUS-DEL-BAN-004",
            "operator": "Volvo Express",
            "from_city": "Delhi",
            "to_city": "Bangalore",
            "departure_time": "18:00",
            "arrival_time": "14:00",
            "duration": "20h 0m",
            "price": 1899,
            "rating": 4.3,
            "seats_left": 8,
            "amenities": ["AC", "WiFi", "Blanket", "Charging", "Snacks"]
        },
        {
            "id": "BUS-DEL-CHN-005",
            "operator": "South Express",
            "from_city": "Delhi",
            "to_city": "Chennai",
            "departure_time": "19:30",
            "arrival_time": "16:30",
            "duration": "21h 0m",
            "price": 1799,
            "rating": 4.1,
            "seats_left": 15,
            "amenities": ["AC", "WiFi", "Water"]
        },
        {
            "id": "BUS-DEL-HYD-006",
            "operator": "Telangana Travels",
            "from_city": "Delhi",
            "to_city": "Hyderabad",
            "departure_time": "20:00",
            "arrival_time": "12:00",
            "duration": "16h 0m",
            "price": 1599,
            "rating": 4.4,
            "seats_left": 10,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Mumbai routes
        {
            "id": "BUS-MUM-GOA-007",
            "operator": "Goa Express",
            "from_city": "Mumbai",
            "to_city": "Goa",
            "departure_time": "22:00",
            "arrival_time": "08:00",
            "duration": "10h 0m",
            "price": 899,
            "rating": 4.2,
            "seats_left": 18,
            "amenities": ["AC", "Water", "Charging"]
        },
        {
            "id": "BUS-MUM-PUN-008",
            "operator": "Pune Connect",
            "from_city": "Mumbai",
            "to_city": "Pune",
            "departure_time": "09:00",
            "arrival_time": "12:30",
            "duration": "3h 30m",
            "price": 399,
            "rating": 4.0,
            "seats_left": 25,
            "amenities": ["AC", "Water"]
        },
        {
            "id": "BUS-MUM-AHM-009",
            "operator": "Gujarat Express",
            "from_city": "Mumbai",
            "to_city": "Ahmedabad",
            "departure_time": "23:00",
            "arrival_time": "08:00",
            "duration": "9h 0m",
            "price": 799,
            "rating": 4.3,
            "seats_left": 12,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Bangalore routes
        {
            "id": "BUS-BAN-MYS-010",
            "operator": "Mysore Express",
            "from_city": "Bangalore",
            "to_city": "Mysore",
            "departure_time": "08:00",
            "arrival_time": "11:00",
            "duration": "3h 0m",
            "price": 299,
            "rating": 4.1,
            "seats_left": 30,
            "amenities": ["AC", "Water"]
        },
        {
            "id": "BUS-BAN-CHN-011",
            "operator": "Tamil Nadu Express",
            "from_city": "Bangalore",
            "to_city": "Chennai",
            "departure_time": "21:00",
            "arrival_time": "06:00",
            "duration": "9h 0m",
            "price": 699,
            "rating": 4.2,
            "seats_left": 20,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Chennai routes
        {
            "id": "BUS-CHN-MAD-012",
            "operator": "Madurai Express",
            "from_city": "Chennai",
            "to_city": "Madurai",
            "departure_time": "22:00",
            "arrival_time": "06:00",
            "duration": "8h 0m",
            "price": 599,
            "rating": 4.0,
            "seats_left": 22,
            "amenities": ["AC", "Water", "Charging"]
        },
        {
            "id": "BUS-CHN-COI-015",
            "operator": "Coimbatore Express",
            "from_city": "Chennai",
            "to_city": "Coimbatore",
            "departure_time": "21:30",
            "arrival_time": "06:30",
            "duration": "9h 0m",
            "price": 699,
            "rating": 4.2,
            "seats_left": 16,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Kolkata routes
        {
            "id": "BUS-KOL-DAR-013",
            "operator": "Darjeeling Express",
            "from_city": "Kolkata",
            "to_city": "Darjeeling",
            "departure_time": "23:00",
            "arrival_time": "10:00",
            "duration": "11h 0m",
            "price": 899,
            "rating": 4.4,
            "seats_left": 14,
            "amenities": ["AC", "WiFi", "Blanket", "Charging"]
        },
        {
            "id": "BUS-KOL-BHU-014",
            "operator": "Bhutan Express",
            "from_city": "Kolkata",
            "to_city": "Bhutan",
            "departure_time": "20:00",
            "arrival_time": "08:00",
            "duration": "12h 0m",
            "price": 1199,
            "rating": 4.3,
            "seats_left": 8,
            "amenities": ["AC", "WiFi", "Water", "Charging", "Snacks"]
        },
        {
            "id": "BUS-KOL-PAT-016",
            "operator": "Patna Express",
            "from_city": "Kolkata",
            "to_city": "Patna",
            "departure_time": "22:30",
            "arrival_time": "08:30",
            "duration": "10h 0m",
            "price": 799,
            "rating": 4.1,
            "seats_left": 18,
            "amenities": ["AC", "Water", "Charging"]
        },
        
        # Hyderabad routes
        {
            "id": "BUS-HYD-VIZ-017",
            "operator": "Vizag Express",
            "from_city": "Hyderabad",
            "to_city": "Vizag",
            "departure_time": "20:00",
            "arrival_time": "08:00",
            "duration": "12h 0m",
            "price": 899,
            "rating": 4.2,
            "seats_left": 12,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-HYD-BAN-018",
            "operator": "Bangalore Connect",
            "from_city": "Hyderabad",
            "to_city": "Bangalore",
            "departure_time": "21:00",
            "arrival_time": "08:00",
            "duration": "11h 0m",
            "price": 1099,
            "rating": 4.3,
            "seats_left": 15,
            "amenities": ["AC", "WiFi", "Water", "Charging"]
        },
        
        # Ahmedabad routes
        {
            "id": "BUS-AHM-RAJ-019",
            "operator": "Rajasthan Express",
            "from_city": "Ahmedabad",
            "to_city": "Jaipur",
            "departure_time": "19:00",
            "arrival_time": "08:00",
            "duration": "13h 0m",
            "price": 999,
            "rating": 4.1,
            "seats_left": 20,
            "amenities": ["AC", "Water", "Charging"]
        },
        {
            "id": "BUS-AHM-DEL-020",
            "operator": "Delhi Express",
            "from_city": "Ahmedabad",
            "to_city": "Delhi",
            "departure_time": "18:30",
            "arrival_time": "08:30",
            "duration": "14h 0m",
            "price": 1199,
            "rating": 4.2,
            "seats_left": 14,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Pune routes
        {
            "id": "BUS-PUN-GOA-021",
            "operator": "Goa Connect",
            "from_city": "Pune",
            "to_city": "Goa",
            "departure_time": "22:00",
            "arrival_time": "08:00",
            "duration": "10h 0m",
            "price": 799,
            "rating": 4.0,
            "seats_left": 22,
            "amenities": ["AC", "Water", "Charging"]
        },
        {
            "id": "BUS-PUN-BAN-022",
            "operator": "Bangalore Express",
            "from_city": "Pune",
            "to_city": "Bangalore",
            "departure_time": "20:30",
            "arrival_time": "08:30",
            "duration": "12h 0m",
            "price": 1099,
            "rating": 4.3,
            "seats_left": 16,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Jaipur routes
        {
            "id": "BUS-JAI-DEL-023",
            "operator": "Delhi Connect",
            "from_city": "Jaipur",
            "to_city": "Delhi",
            "departure_time": "08:00",
            "arrival_time": "13:30",
            "duration": "5h 30m",
            "price": 399,
            "rating": 4.0,
            "seats_left": 28,
            "amenities": ["AC", "Water"]
        },
        {
            "id": "BUS-JAI-MUM-024",
            "operator": "Mumbai Express",
            "from_city": "Jaipur",
            "to_city": "Mumbai",
            "departure_time": "19:00",
            "arrival_time": "08:00",
            "duration": "13h 0m",
            "price": 1199,
            "rating": 4.2,
            "seats_left": 18,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Goa routes
        {
            "id": "BUS-GOA-BAN-025",
            "operator": "Bangalore Express",
            "from_city": "Goa",
            "to_city": "Bangalore",
            "departure_time": "20:00",
            "arrival_time": "08:00",
            "duration": "12h 0m",
            "price": 999,
            "rating": 4.1,
            "seats_left": 20,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-GOA-HYD-026",
            "operator": "Hyderabad Connect",
            "from_city": "Goa",
            "to_city": "Hyderabad",
            "departure_time": "21:00",
            "arrival_time": "08:00",
            "duration": "11h 0m",
            "price": 899,
            "rating": 4.0,
            "seats_left": 24,
            "amenities": ["AC", "Water", "Charging"]
        },
        
        # Kota routes
        {
            "id": "BUS-JAI-KOT-027",
            "operator": "Kota Express",
            "from_city": "Jaipur",
            "to_city": "Kota",
            "departure_time": "08:30",
            "arrival_time": "12:00",
            "duration": "3h 30m",
            "price": 299,
            "rating": 4.2,
            "seats_left": 25,
            "amenities": ["AC", "Water"]
        },
        {
            "id": "BUS-KOT-JAI-028",
            "operator": "Rajasthan Connect",
            "from_city": "Kota",
            "to_city": "Jaipur",
            "departure_time": "14:00",
            "arrival_time": "17:30",
            "duration": "3h 30m",
            "price": 299,
            "rating": 4.1,
            "seats_left": 30,
            "amenities": ["AC", "Water"]
        },
        {
            "id": "BUS-KOT-DEL-029",
            "operator": "Delhi Express",
            "from_city": "Kota",
            "to_city": "Delhi",
            "departure_time": "22:00",
            "arrival_time": "06:00",
            "duration": "8h 0m",
            "price": 699,
            "rating": 4.3,
            "seats_left": 18,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-DEL-KOT-030",
            "operator": "Kota Connect",
            "from_city": "Delhi",
            "to_city": "Kota",
            "departure_time": "20:00",
            "arrival_time": "04:00",
            "duration": "8h 0m",
            "price": 699,
            "rating": 4.2,
            "seats_left": 22,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        
        # Udaipur routes
        {
            "id": "BUS-JAI-UDA-031",
            "operator": "Udaipur Express",
            "from_city": "Jaipur",
            "to_city": "Udaipur",
            "departure_time": "19:00",
            "arrival_time": "06:00",
            "duration": "11h 0m",
            "price": 799,
            "rating": 4.4,
            "seats_left": 15,
            "amenities": ["AC", "WiFi", "Water", "Charging"]
        },
        {
            "id": "BUS-UDA-JAI-032",
            "operator": "Pink City Express",
            "from_city": "Udaipur",
            "to_city": "Jaipur",
            "departure_time": "20:00",
            "arrival_time": "07:00",
            "duration": "11h 0m",
            "price": 799,
            "rating": 4.3,
            "seats_left": 20,
            "amenities": ["AC", "WiFi", "Water", "Charging"]
        },
        {
            "id": "BUS-UDA-MUM-033",
            "operator": "Mumbai Express",
            "from_city": "Udaipur",
            "to_city": "Mumbai",
            "departure_time": "18:00",
            "arrival_time": "08:00",
            "duration": "14h 0m",
            "price": 1299,
            "rating": 4.2,
            "seats_left": 12,
            "amenities": ["AC", "WiFi", "Blanket", "Charging"]
        },
        
        # Indore routes
        {
            "id": "BUS-IND-MUM-034",
            "operator": "Mumbai Connect",
            "from_city": "Indore",
            "to_city": "Mumbai",
            "departure_time": "21:00",
            "arrival_time": "08:00",
            "duration": "11h 0m",
            "price": 899,
            "rating": 4.1,
            "seats_left": 24,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-MUM-IND-035",
            "operator": "Indore Express",
            "from_city": "Mumbai",
            "to_city": "Indore",
            "departure_time": "20:00",
            "arrival_time": "07:00",
            "duration": "11h 0m",
            "price": 899,
            "rating": 4.0,
            "seats_left": 28,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-IND-DEL-036",
            "operator": "Delhi Express",
            "from_city": "Indore",
            "to_city": "Delhi",
            "departure_time": "19:00",
            "arrival_time": "08:00",
            "duration": "13h 0m",
            "price": 1099,
            "rating": 4.3,
            "seats_left": 16,
            "amenities": ["AC", "WiFi", "Water", "Charging"]
        },
        
        # Lucknow routes
        {
            "id": "BUS-LUC-DEL-037",
            "operator": "Delhi Express",
            "from_city": "Lucknow",
            "to_city": "Delhi",
            "departure_time": "22:00",
            "arrival_time": "08:00",
            "duration": "10h 0m",
            "price": 799,
            "rating": 4.2,
            "seats_left": 20,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-DEL-LUC-038",
            "operator": "Lucknow Connect",
            "from_city": "Delhi",
            "to_city": "Lucknow",
            "departure_time": "21:00",
            "arrival_time": "07:00",
            "duration": "10h 0m",
            "price": 799,
            "rating": 4.1,
            "seats_left": 25,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-LUC-MUM-039",
            "operator": "Mumbai Express",
            "from_city": "Lucknow",
            "to_city": "Mumbai",
            "departure_time": "18:00",
            "arrival_time": "12:00",
            "duration": "18h 0m",
            "price": 1499,
            "rating": 4.4,
            "seats_left": 10,
            "amenities": ["AC", "WiFi", "Blanket", "Charging", "Snacks"]
        },
        
        # Bhopal routes
        {
            "id": "BUS-BHO-DEL-040",
            "operator": "Delhi Express",
            "from_city": "Bhopal",
            "to_city": "Delhi",
            "departure_time": "20:00",
            "arrival_time": "08:00",
            "duration": "12h 0m",
            "price": 999,
            "rating": 4.2,
            "seats_left": 18,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-DEL-BHO-041",
            "operator": "Bhopal Connect",
            "from_city": "Delhi",
            "to_city": "Bhopal",
            "departure_time": "19:00",
            "arrival_time": "07:00",
            "duration": "12h 0m",
            "price": 999,
            "rating": 4.1,
            "seats_left": 22,
            "amenities": ["AC", "WiFi", "Charging"]
        },
        {
            "id": "BUS-BHO-MUM-042",
            "operator": "Mumbai Express",
            "from_city": "Bhopal",
            "to_city": "Mumbai",
            "departure_time": "21:00",
            "arrival_time": "08:00",
            "duration": "11h 0m",
            "price": 899,
            "rating": 4.3,
            "seats_left": 16,
            "amenities": ["AC", "WiFi", "Water", "Charging"]
        }
    ]

    # Very simple in-memory points store for demo
    user_points = {}

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok"})

    @app.post("/api/search")
    def search_buses():
        payload = request.get_json(force=True, silent=True) or {}
        from_city = (payload.get("from") or "").strip().lower()
        to_city = (payload.get("to") or "").strip().lower()
        date_str = (payload.get("date") or "").strip()

        # Validate date format (YYYY-MM-DD)
        if date_str:
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                return jsonify({"error": "Invalid date format. Use YYYY-MM-DD."}), 400

        results = []
        for bus in demo_buses:
            from_match = not from_city or from_city in bus["from_city"].lower()
            to_match = not to_city or to_city in bus["to_city"].lower()
            if from_match and to_match:
                results.append(bus)
        
        # If no matches found, return some popular routes
        if not results:
            results = demo_buses[:3]

        return jsonify({"buses": results})

    @app.post("/api/book")
    def book_bus():
        payload = request.get_json(force=True, silent=True) or {}
        bus_id = payload.get("busId")
        passengers = int(payload.get("passengers") or 1)
        user_id = payload.get("userId") or "demo-user"

        if not bus_id:
            return jsonify({"error": "busId is required"}), 400

        bus = next((b for b in demo_buses if b["id"] == bus_id), None)
        if not bus:
            return jsonify({"error": "Bus not found"}), 404

        if passengers > bus["seats_left"]:
            return jsonify({"error": "Not enough seats available"}), 400

        # Deduct seats
        bus["seats_left"] -= passengers

        # Points: simple rule = 1 point per Rs 10 spent
        total_price = passengers * bus["price"]
        earned_points = total_price // 10
        user_points[user_id] = user_points.get(user_id, 0) + int(earned_points)

        booking_id = str(uuid.uuid4())
        return jsonify({
            "bookingId": booking_id,
            "earnedPoints": int(earned_points),
            "totalPrice": total_price,
            "bus": bus,
        })

    @app.get("/api/points")
    def get_points():
        user_id = request.args.get("userId") or "demo-user"
        return jsonify({"userId": user_id, "points": int(user_points.get(user_id, 0))})

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)



from pyscript import display, document

# Define club information using dictionaries
club_info = {
            "art": { 
                "name": "Art Club",
                "description": 
                        "Explore art mediums and techniques & discover your personal art style.",
                "meeting_time": "Every Monday",
                "location": "Art Gallery Room",
                "moderator": "Mr. Leonardo DiCaprio Vinci",
                "members": 20,
                "category": "Non-academic"
            },
            "book": { 
                "name": "Book Club",
                "description": "Come together to read amazing stories and share insights.",
                "meeting_time": "Every Friday",
                "location": "Library",
                "moderator": "Ms. Belle French",
                "members": 18,
                "category": "Academic"
            },
            "chess": {
                "name": "Chess Club",
                "description": "Hone your skills and learn various strategies in chess.",
                "meeting_time": "Every Thursday",
                "location": "Room 204",
                "moderator": "Mr. Luis Ramírez de Lucena",
                "members": 25,
                "category": "Non-academic"
            },
            "debate": {
                "name": "Debate Club",
                "description": "Learn the art of persuasion and argumentation.",
                "meeting_time": "Every Tuesday",
                "location": "Room 411",
                "moderator": "Ms. Cher Horowitz",
                "members": 16,
                "category": "Academic"
            },
            "math-sci": { 
                "name": "Math-Sci Club",
                "description": "Improve your skill in Math and Science and compete in competitions.",
                "meeting_time": "Every Wednesday",
                "location": "Room 314",
                "moderator": "Ms. Cady Norbury",
                "members": 20,
                "category": "Academic"
            },
            "newspaper": {
                "name": "School Newspaper",
                "description": "Write about the latest news about the world and new events at school.",
                "meeting_time": "Every Monday",
                "location": "Room 407",
                "moderator": "Ms. Nikki Maxwell",
                "members": 15,
                "category": "Academic"
            },
            "orchestra": {
                "name": "School Orchestra",
                "description": "Learn and perform musical pieces together.",
                "meeting_time": "Every Wednesday and Friday",
                "location": "Music Room",
                "moderator": "Mr. Jar Monde",
                "members": 30,
                "category": "Non-academic"
            },
            "theatre": {
                "name": "Theatre Club",
                "description": "For students who love singing, dancing, acting, and stage production.",
                "meeting_time": "Every Tuesday and Thursday",
                "location": "Grand Theater",
                "moderator": "Ms. Arianne Aguilar",
                "members": 40,
                "category": "Non-academic"
            },
            "": {
                "name": "",
                "description": "",
                "meeting_time": "",
                "location": "",
                "moderator": "",
                "members": "",
                "category": ""
            }
        }
        
def show_club_info(e):
    document.getElementById('club-info').innerHTML = " "
    selected_club = document.getElementById("club-select").value
    info = club_info.get(selected_club, club_info[""])
            
    output = f"""
            {info['name']}
            Description:{info['description']}
            Meeting Time: {info['meeting_time']}
            Location: {info['location']}
            Club Moderator: {info['moderator']}
            Number of Members: {info['members']}
            Category: {info['category']}
            """
    display(output, target="club-info")
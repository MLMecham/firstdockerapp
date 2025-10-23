import streamlit as st
import pandas as pd
from functions.teams import grab_teams, grab_team_members
from functions.load_image import load_pokemon_image

st.title("Team Builder")

# Check login
if not st.session_state.get("logged_in", False):
    st.warning("You need to log in to access the Team Builder.")
    st.info("Use the sidebar to navigate to the Login Page.")
else:
    username = st.session_state.username
    st.success(f"Welcome, {username}!")

    # Grab all teams for the logged-in user
    teams_df = grab_teams(username)

    if teams_df.empty:
        st.info("You have no teams yet. Create one!")
    else:
        st.subheader("Your Teams")

        # Iterate over each team
        for _, row in teams_df.iterrows():
            team_id = row["id"]
            team_name = row["name"]
            
            # Display each team in an expander
            with st.expander(f"{team_name} (ID: {team_id})"):
                members_df = grab_team_members(team_id)

                if members_df.empty:
                    st.write("No members yet.")
                else:
                    # Display Pokémon names and images
                    for _, member in members_df.iterrows():
                        display_name = member['nickname'] if pd.notna(member['nickname']) else member['pokemon_name']
                        st.write(display_name)
                        if member.get('pokemon_image'):
                            img = load_pokemon_image(member['pokemon_image'])
                            st.image(img, width=100)

                    # Optional: Add edit button inside expander
                    if st.button(f"Edit {team_name}", key=f"edit_{team_id}"):
                        st.write(f"You clicked to edit team {team_name}.")
                        # TODO: Add editable fields or drag/drop interface for team members

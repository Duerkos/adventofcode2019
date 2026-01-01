import streamlit as st
import plotly as plotly
import plotly.graph_objs as go
import plotly.express as px
import polars as pl
import pandas as pd
import time
import sys
import os
import z3
sys.path.append(os.path.abspath("/Repos/adventofcode2019/2019"))
import day1, day2, day3, day4

from advent_helper import read_line_file, read_intcode
st.set_page_config(layout="wide")
st.header("This is Advent of Code 2019 with sometimes visualizations")
cols = st.columns([3,3,20], vertical_alignment="bottom")
with cols[0]:
    st.page_link(page="https://adventofcode.com/2019/", label="Advent Of Code web")
with cols[1]:
    day_input = st.selectbox(label="Day: ",options=range(1,25))
match day_input:
    case 1:
        full_day1_mass = read_line_file("2019", "1", "int")
        st.dataframe(full_day1_mass)
        st.markdown(f"Day 1 first part: {day1.sum_fuel(full_day1_mass)}")
        st.markdown(f"Day 1 second part: {day1.sum_recursive_fuel(full_day1_mass)}")
    case 2:
        intcodes_day2 = read_intcode("opcode-2")
        intcodes_day2[1] = 12
        intcodes_day2[2] = 2
        st.text(intcodes_day2)
        st.markdown(f"Day 2 first part: {day2.process_intcode(0, intcodes_day2)}")
        st.text(intcodes_day2[0])
        day2_2result = day2.intcode_noun_verb(read_intcode("opcode-2"))
        st.markdown(f"Day 2 2nd part: {day2_2result}")
    case 3:
        day_3_lines = read_line_file("2019","3","list")
        wires = []
        fig_3 = go.Figure()
        colors = ["green","red"]
        for idx, wire in enumerate(day_3_lines):
            wires.append(day3.get_coordinates_wire(wire, idx))
        for idx, wire in enumerate(wires):
            fig_3.add_traces(
                (go.Scatter(x=wire["x"], y=wire["y"],
                                    mode='lines',
                                    name='wire '+str(idx),
                                    marker=dict(size=12,
                                        line=dict(width=2,
                                            color=colors[idx])),)))
        vortices = day3.get_vortices(wires)
        fig_3.add_traces(
                (go.Scatter(x=vortices["x"], y=vortices["y"],
                                    mode='markers',
                                    name='vortices')))
        closest_vortice = day3.get_closest_vortice(wires)
        fig_3.add_traces(
                (go.Scatter(x=[0, closest_vortice["x"]], y=[0, closest_vortice["y"]],
                                    mode='markers',
                                    marker=dict(size=12,
                                        line=dict(width=2,
                                            color='DarkSlateGrey')),
                                    name='closest to 0')))
        less_steps = day3.get_shortest_steps_vortice(wires)
        fig_3.add_traces(
                (go.Scatter(x=[0, less_steps["x"]], y=[0, less_steps["y"]],
                                    mode='markers',
                                    marker=dict(size=12,
                                        line=dict(width=2,
                                            color='DarkSlateGrey')),
                                    name='less steps')))
        fig_3.update_layout(height=900)
        st.plotly_chart(fig_3)
        st.markdown("distance: "+ str(closest_vortice["sum"]))
        st.markdown("steps: "+ str(less_steps["steps_sum"]))
    case 4:
        correct_numbers = day4.get_filtered_numbers(day4.build_list_ascending(6),146810,612564)
        correct_numbers_2 = day4.get_filtered_numbers(day4.build_list_ascending(6),146810,612564,True)
        st.plotly_chart(px.scatter(x=correct_numbers))
        st.markdown(f"Day 4 1st part: {len(correct_numbers)}")
        st.markdown(f"Day 4 2nd part: {len(correct_numbers_2)}")
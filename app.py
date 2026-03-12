import ecds_match_finder
from shiny import App, ui, render, reactive
from datetime import datetime


app_ui = ui.page_fluid(
    ui.h2("ECDS Diagnosis Finder"),
    ui.h3("This app recommends valid diagnoses from the Emergency Care Data Set, it does not replace clinical judgement."
          "\n The user holds all responsibility to ensure the accuracy of clinical documentation"
          "\n Please do not enter any patient identifiable information"),
    ui.panel_well(
        ui.input_text("input_text",
                      "Write your impression, and we will recommend valid entries:",
                      placeholder="Your impression"),
        ui.input_action_button("go_button", "Find Diagnosis"),
        ui.output_ui("result"),
    )
)


def server(input, output, session):
    # Track timestamps to control when feedback is allowed and prevent multiple responses per search
    search_ts = reactive.Value(None)
    feedback_ts = reactive.Value(None)
    @render.ui
    @reactive.event(input.go_button)
    def result():
        impression = input.input_text()
        diagnosis_list = ecds_match_finder.top_matches(impression, n=10)
        html = "<pre>" + "\n".join(diagnosis_list) + "</pre>"
        return ui.HTML(html)

app = App(app_ui, server)
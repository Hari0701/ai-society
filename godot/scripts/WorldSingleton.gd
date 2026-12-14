extends Node

## Autoloaded as "World". Owns the HTTP call to the backend and the
## dialogue/prompt UI, so any NPC or the player can reach it from anywhere.

const BACKEND_URL := "http://127.0.0.1:8787/interact"

var _http: HTTPRequest
var _prompt_label: Label
var _dialogue_box: Control
var _dialogue_label: Label
var _pending_npc_id: String = ""

func _ready() -> void:
	_http = HTTPRequest.new()
	add_child(_http)
	_http.request_completed.connect(_on_request_completed)

func register_ui(prompt_label: Label, dialogue_box: Control, dialogue_label: Label) -> void:
	_prompt_label = prompt_label
	_dialogue_box = dialogue_box
	_dialogue_label = dialogue_label
	_dialogue_box.visible = false
	_prompt_label.visible = false

func show_prompt(text: String) -> void:
	if _prompt_label:
		_prompt_label.text = text
		_prompt_label.visible = true

func hide_prompt() -> void:
	if _prompt_label:
		_prompt_label.visible = false

func talk_to(npc_id: String, player_action: String = "walks up and starts a conversation") -> void:
	_pending_npc_id = npc_id
	_dialogue_label.text = "…"
	_dialogue_box.visible = true

	var body := JSON.stringify({"npc_id": npc_id, "player_action": player_action})
	var headers := ["Content-Type: application/json"]
	_http.request(BACKEND_URL, headers, HTTPClient.METHOD_POST, body)

func _on_request_completed(_result, response_code: int, _headers, body: PackedByteArray) -> void:
	if response_code != 200:
		_dialogue_label.text = "(%s didn't respond — is the backend running on :8787?)" % _pending_npc_id
		return
	var parsed = JSON.parse_string(body.get_string_from_utf8())
	if parsed and parsed.has("npc_line"):
		_dialogue_label.text = parsed["npc_line"]
	else:
		_dialogue_label.text = "(malformed response)"

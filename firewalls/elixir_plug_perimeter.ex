defmodule OpenResearchPerimeter.Http451Plug do
  @moduledoc """
  Deterministically compiled Elixir Plug enforcing HTTP 451 Unavailable For Legal Reasons
  with Section 2 Legal Notice Safe Harbor (`2026.12.28`).
  """
  import Plug.Conn

  @safe_harbor_paths MapSet.new(["/LEGAL_CONTRACT.md", "/LEGAL_CONTRACT.txt", "/robots.txt", "/ai.txt", "/.well-known/tdmrep.json"])
  @banned_agent_tokens ["claude-searchbot", "claude-user", "claude-web", "claudebot", "anthropic-ai"]

  def init(options), do: options

  def call(connection, _options) do
    if MapSet.member?(@safe_harbor_paths, connection.request_path) do
      connection
    else
      user_agent =
        connection
        |> get_req_header("user-agent")
        |> List.first("")
        |> String.downcase()

      if Enum.any?(@banned_agent_tokens, &String.contains?(user_agent, &1)) do
        connection
        |> put_resp_header("link", "</LEGAL_CONTRACT.md>; rel=\"blocked-by\"")
        |> put_resp_content_type("text/plain")
        |> send_resp(451, "HTTP 451 Unavailable For Legal Reasons: Disqualified under /LEGAL_CONTRACT.md\n")
        |> halt()
      else
        connection
      end
    end
  end
end

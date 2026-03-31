{{- define "sotset.fullname" -}}{{ .Release.Name }}-{{ .Chart.Name }}{{- end }}
{{- define "sotset.labels" -}}app.kubernetes.io/name: {{ .Chart.Name }}
app.kubernetes.io/instance: {{ .Release.Name }}{{- end }}

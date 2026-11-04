typedef struct { uint32_t src_ip, dst_ip; uint8_t proto_id, op; } flow_t;
static const flow_t BASELINE[] = {          /* gravado no firmware     */
    { IP(192,168,0,29), IP(192,168,0,11), PROTO_MODBUS, OP_READ },
    { IP(192,168,0,11), IP(192,168,0,29), PROTO_MODBUS, OP_READ },
    { IP(192,168,0,11), IP(192,168,0,12), PROTO_S7,     OP_READ },
    { IP(192,168,0,12), IP(192,168,0,11), PROTO_S7,     OP_READ },
};
/* stats.c: roda quando a janela de 10 s fecha, antes de publicar */
void stats_check_baseline(const stats_window_t *w) {
    for (size_t i = 0; i < N_BASELINE; i++)
        if (stats_find(w, &BASELINE[i]) == NULL)
            alert_raise("R05", SEV_MED, &BASELINE[i]);       /* sumiu */
    for (size_t i = 0; i < w->n; i++)
        if (!baseline_has(&w->entry[i]))
            alert_raise("R06", SEV_LOW, &w->entry[i]);        /* novo  */
}

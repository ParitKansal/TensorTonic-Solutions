import pandas as pd
import numpy as np

def point_in_time_join(events, feature_rows, ttl) -> list:

    if len(events) == 0:
        return []

    if len(feature_rows) == 0:
        return [{**x, 'value': None} for x in events]

    events = pd.DataFrame(events)
    feature_rows = pd.DataFrame(feature_rows)

    feature_rows.sort_values(by=['timestamp'], inplace=True, kind='stable')

    temp = events.merge(feature_rows, on=['entity_id'], how='left')

    temp = temp[temp['timestamp_x'] >= temp['timestamp_y']]

    # Group before merging back with events
    temp = temp.groupby(['entity_id', 'timestamp_x']).tail(1)

    temp = events.merge(
        temp,
        left_on=['entity_id', 'timestamp'],
        right_on=['entity_id', 'timestamp_x'],
        how='left'
    )[['entity_id', 'timestamp', 'value', 'timestamp_y']]

    temp['diff'] = temp['timestamp'] - temp['timestamp_y']

    temp['value'] = temp['value'].mask(temp['diff'] > ttl, None)

    temp['value'] = temp['value'].astype(object).where(
        temp['value'].notna(), None
    )

    return temp[['entity_id', 'timestamp', 'value']].to_dict('records')
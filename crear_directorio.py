import boto3

def lambda_handler(event, context):
    nombre_bucket = event['body']['bucket']
    nombre_directorio = event['body']['directorio']
    
    if not nombre_directorio.endswith('/'):
        nombre_directorio += '/'
        
    s3 = boto3.client('s3')
    
    try:
        s3.put_object(Bucket=nombre_bucket, Key=nombre_directorio)
        return {
            'statusCode': 200,
            'message': f'Directorio {nombre_directorio} creado en {nombre_bucket}'
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'error': str(e)
        }